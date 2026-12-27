#!/usr/bin/env python3
"""
Translate English repo descriptions via the Cursor SDK.

For each description/{owner}/{repo}/description_en.txt, the agent writes:
  description/{owner}/{repo}/description_{lang}.txt

Languages (default):
  zh-CN 简体中文 | zh-TW 繁體中文 | ja 日本語 | ko 한국어 |
  fr Français | de Deutsch | es Español | it Italiano | ru Русский

Prerequisites:
    python3 -m pip install 'cursor-sdk>=1.0.26'
    export CURSOR_API_KEY=<your key from https://cursor.com/settings>

Usage:
    python scripts/translate-descriptions-cli.py                  # fill all missing
    python scripts/translate-descriptions-cli.py --list-missing   # scan only
    python scripts/translate-descriptions-cli.py --repos owner/repo
    DESC_REPOS="owner/repo" python scripts/translate-descriptions-cli.py --repos-env DESC_REPOS
    python scripts/translate-descriptions-cli.py --langs zh-CN,ja --limit 5
    python scripts/translate-descriptions-cli.py --force --repos owner/repo
    python scripts/translate-descriptions-cli.py --dry-run
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import subprocess
import sys
import time
from pathlib import Path

from description_paths import (
    description_en_path,
    description_lang_path,
    normalize_repo_slug,
)

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_MODEL = "auto"
DESC_DIR = ROOT_DIR / "description"

# GitHub-hosted jobs still cap at ~6h; --commit-every saves progress.
REPO_SLUG_RE = re.compile(r"^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$")
LANG_CODE_RE = re.compile(r"^[A-Za-z]{2}(-[A-Za-z]{2})?$")

# code → native display name (used in prompts)
LANGS: dict[str, str] = {
    "zh-CN": "简体中文",
    "zh-TW": "繁體中文",
    "ja": "日本語",
    "ko": "한국어",
    "fr": "Français",
    "de": "Deutsch",
    "es": "Español",
    "it": "Italiano",
    "ru": "Русский",
}
# Derived from LANGS so keep/discard cannot drift when a language is added.
TRANSLATION_KEEP_RE = re.compile(
    r"^description/[^/]+/[^/]+/description_("
    + "|".join(re.escape(c) for c in LANGS)
    + r")\.txt$"
)


def parse_repo_slug(slug: str) -> tuple[str, str]:
    cleaned = slug.strip().strip("/")
    if not REPO_SLUG_RE.fullmatch(cleaned):
        sys.exit(
            f"ERROR: invalid repo slug {slug!r} "
            "(expected owner/repo with [A-Za-z0-9._-] only)"
        )
    owner, repo = cleaned.split("/", 1)
    return normalize_repo_slug(owner, repo)


def slugs_from_env(var_name: str) -> list[str]:
    raw = os.environ.get(var_name, "")
    return [tok for tok in raw.replace("\n", " ").split(" ") if tok]


def parse_lang_codes(raw: str) -> list[str]:
    """Parse comma/space-separated lang codes; empty ⇒ all default langs."""
    if not raw.strip():
        return list(LANGS.keys())
    codes: list[str] = []
    for tok in raw.replace(",", " ").split():
        if not LANG_CODE_RE.fullmatch(tok):
            sys.exit(f"ERROR: invalid language code {tok!r}")
        if tok not in LANGS:
            sys.exit(
                f"ERROR: unsupported language {tok!r}. "
                f"Supported: {', '.join(LANGS)}"
            )
        if tok not in codes:
            codes.append(tok)
    return codes


def en_path(owner: str, repo: str) -> Path:
    owner, repo = normalize_repo_slug(owner, repo)
    return description_en_path(owner, repo)


def lang_path(owner: str, repo: str, code: str) -> Path:
    owner, repo = normalize_repo_slug(owner, repo)
    return description_lang_path(owner, repo, code)


def _read_text(path: Path) -> str:
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def _is_placeholder_text(text: str) -> bool:
    """True for the one-line stubs agents used when a summary was missing."""
    normalized = " ".join(text.strip().split()).lower()
    return normalized in {
        "no description available.",
        "no archive available.",
    }


def _usable_summary(text: str) -> bool:
    return bool(text.strip()) and not _is_placeholder_text(text)


def has_en(owner: str, repo: str) -> bool:
    return _usable_summary(_read_text(en_path(owner, repo)))


def needs_lang(owner: str, repo: str, code: str) -> bool:
    # A placeholder English source has nothing to translate. A placeholder
    # translation does not count as done when the English summary is real.
    if not _usable_summary(_read_text(en_path(owner, repo))):
        return False
    return not _usable_summary(_read_text(lang_path(owner, repo, code)))


def list_repos_with_en() -> list[tuple[str, str]]:
    repos: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    if not DESC_DIR.is_dir():
        return repos
    for owner_dir in sorted(DESC_DIR.iterdir()):
        if not owner_dir.is_dir():
            continue
        for repo_dir in sorted(owner_dir.iterdir()):
            if not repo_dir.is_dir():
                continue
            if has_en(owner_dir.name, repo_dir.name):
                owner, repo = normalize_repo_slug(owner_dir.name, repo_dir.name)
                key = (owner.lower(), repo.lower())
                if key in seen:
                    continue
                seen.add(key)
                repos.append((owner, repo))
    return repos


def missing_langs_for(
    owner: str, repo: str, langs: list[str], force: bool
) -> list[str]:
    if force:
        return list(langs)
    return [c for c in langs if needs_lang(owner, repo, c)]


def list_missing_work(
    langs: list[str], force: bool
) -> list[tuple[str, str, list[str]]]:
    """Repos that have EN but still need one or more translations."""
    work: list[tuple[str, str, list[str]]] = []
    for owner, repo in list_repos_with_en():
        missing = missing_langs_for(owner, repo, langs, force=force)
        if missing:
            work.append((owner, repo, missing))
    return work


def print_scan_report(work: list[tuple[str, str, list[str]]], langs: list[str]) -> None:
    with_en = list_repos_with_en()
    print("Scan description_en.txt vs translations")
    print(f"  repos with EN        : {len(with_en)}")
    print(f"  target languages     : {', '.join(langs)}")
    print(f"  repos needing work   : {len(work)}")
    print(f"MISSING_COUNT={len(work)}")
    preview = work if len(work) <= 40 else work[:40]
    for owner, repo, missing in preview:
        print(f"  - {owner}/{repo}  ({', '.join(missing)})")
    if len(work) > 40:
        print(f"  ... and {len(work) - 40} more")


# Last "Done: owner/repo (...)" line in agent stdout (slug must match exactly).
DONE_LINE_RE = re.compile(
    r"^Done:\s*([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)\s*\(([^)]*)\)\s*$",
    re.MULTILINE,
)
# CSI color / style sequences that some CLI builds wrap around Done lines.
ANSI_ESCAPE_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def _strip_ansi(text: str) -> str:
    return ANSI_ESCAPE_RE.sub("", text)


def build_prompt(owner: str, repo: str, langs: list[str]) -> str:
    slug = f"{owner}/{repo}"
    src = f"description/{owner}/{repo}/description_en.txt"
    target_paths = [
        f"description/{owner}/{repo}/description_{code}.txt" for code in langs
    ]
    targets = "\n".join(
        f"  - {path}  ({LANGS[code]})"
        for code, path in zip(langs, target_paths)
    )
    # langs is never empty in normal runs; keep verify_cmd shell-safe anyway.
    verify_cmd = (
        " && ".join(f'test -s "{p}"' for p in target_paths) if target_paths else "true"
    )
    langs_csv = ", ".join(langs)
    return f"""\
You are translating one English repository description for the
awesome-game-security curated list.

EXACT_SLUG (copy character-for-character; do NOT autocorrect or "fix"):
  {slug}

Source file (read ONLY this):
  {src}

Target files (create/overwrite ONLY these paths):
{targets}

Slug discipline (critical — past failures):
- The directory/repo name is exactly "{repo}" under owner "{owner}".
- Do NOT invent lookalike names (e.g. KDtour ≠ KDmapper, tour ≠ mapper).
- Do NOT substitute a different repo because the name "looks similar".
- Every path you touch MUST contain /{owner}/{repo}/ exactly as written.
- The final Done line MUST use EXACT_SLUG={slug} with no spelling changes.

Follow these steps exactly:

1. Read ONLY {src}. Do not read archives, other description/*/*, or sibling repos.
2. Translate the English text into each target language listed above.
3. Write each translation to its target file (plain UTF-8 text). Create parent
   dirs if needed. Paths must match the list above exactly.
4. Translation rules:
   - Preserve meaning, technical terms, and tone
   - Keep roughly the same length (3–5 sentences when the source is)
   - Plain text only: no markdown, no headers, no bullet points
   - Do NOT add the repo URL or owner/repo slug
   - Do NOT wrap the text in quotes
   - Keep well-known product/tool names (e.g. Unreal Engine, IDA, DirectX)
     in their common local form or original English when that is natural
5. If the source is missing, empty, or only the line "No description available."
   or "No archive available.", do not write any target file and do not print Done.
   Never write "No description available." when the source has a real summary.
6. BEFORE printing Done, verify on disk (run a shell check), e.g.:
   {verify_cmd}
   If any test fails, write/fix the missing files — do NOT print Done yet.

Hard constraints:
- ONLY create/modify the target files listed above
- Do NOT modify {src} or any other path
- Do NOT run git, gh, push, or commit
- You MUST actually write every target file to disk before finishing
- Printing Done without non-empty target files is a hard failure
- When finished, print exactly one line (slug must match EXACT_SLUG):
  Done: {slug} ({langs_csv})
"""


def parse_done_slug(output: str) -> tuple[str | None, str | None]:
    """Return (slug, langs_inside_parens) from the last Done: line, else (None, None)."""
    cleaned = _strip_ansi(output or "").replace("\r\n", "\n").replace("\r", "\n")
    matches = DONE_LINE_RE.findall(cleaned)
    if not matches:
        return None, None
    slug, langs_part = matches[-1]
    return slug, langs_part.strip()


def check_done_line(
    output: str, owner: str, repo: str
) -> tuple[bool, str]:
    """Validate agent claimed the correct EXACT_SLUG in Done:."""
    expected = f"{owner}/{repo}"
    slug, _langs = parse_done_slug(output)
    if slug is None:
        return False, "no Done: owner/repo (...) line in agent output"
    if slug != expected:
        return (
            False,
            f"Done slug mismatch: agent said {slug!r}, expected {expected!r} "
            "(possible lookalike hallucination)",
        )
    return True, f"Done slug ok: {slug}"


def _git(*args: str, check: bool = True) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        ["git", *args],
        cwd=ROOT_DIR,
        capture_output=True,
        check=check,
    )


def _discard_path(rel: str) -> None:
    path = ROOT_DIR / rel
    checked = _git("checkout", "--", rel, check=False)
    if checked.returncode != 0 and path.exists():
        if path.is_dir():
            shutil.rmtree(path, ignore_errors=True)
        else:
            path.unlink(missing_ok=True)


def discard_non_translations(keep: list[Path]) -> None:
    """Drop agent side-effects; only preserve the translation paths we intend to commit."""
    keep_set = {str(p.relative_to(ROOT_DIR)) for p in keep}
    proc = _git("ls-files", "-m", "-o", "--exclude-standard", check=False)
    for line in proc.stdout.decode().splitlines():
        rel = line.strip()
        if not rel:
            continue
        if TRANSLATION_KEEP_RE.match(rel):
            # Revert other repos' translation edits; keep only this commit batch.
            # A kept path must still be a non-empty real translation. If the
            # agent deleted one, or replaced it with a placeholder while English
            # exists, put the HEAD blob back instead of committing that loss.
            if rel not in keep_set or not _keepable_translation(rel):
                if rel in keep_set and _head_translation_usable(rel):
                    print(f"  [GIT] restore translation {rel}")
                    _git("checkout", "HEAD", "--", rel, check=False)
                else:
                    _discard_path(rel)
            continue
        _discard_path(rel)


def _origin_file_nonempty(branch: str, rel: str) -> bool:
    """True if origin/<branch> already has a non-empty blob at rel."""
    if _git("cat-file", "-e", f"origin/{branch}:{rel}", check=False).returncode != 0:
        return False
    shown = _git("show", f"origin/{branch}:{rel}", check=False)
    return bool(shown.stdout.strip())


def _head_blob_exists(rel: str) -> bool:
    return _git("cat-file", "-e", f"HEAD:{rel}", check=False).returncode == 0


def _missing_or_empty(rel: str) -> bool:
    path = ROOT_DIR / rel
    return not path.is_file() or path.stat().st_size == 0


def _en_rel_for(rel: str) -> str:
    return rel.rsplit("/", 1)[0] + "/description_en.txt"


def _head_text(rel: str) -> str:
    shown = _git("show", f"HEAD:{rel}", check=False)
    if shown.returncode != 0:
        return ""
    return shown.stdout.decode(errors="replace")


def _blocked_placeholder(rel: str) -> bool:
    """Placeholder translation while a real English summary exists."""
    if not _is_placeholder_text(_read_text(ROOT_DIR / rel)):
        return False
    return _usable_summary(_read_text(ROOT_DIR / _en_rel_for(rel)))


def _keepable_translation(rel: str) -> bool:
    return not _missing_or_empty(rel) and not _blocked_placeholder(rel)


def _head_translation_usable(rel: str) -> bool:
    if not _head_blob_exists(rel):
        return False
    return _usable_summary(_head_text(rel))


def _rels_without_deletions(rels: list[str]) -> list[str]:
    """Never stage a deletion, an emptied file, or a placeholder over a real summary."""
    safe: list[str] = []
    for rel in rels:
        if _head_blob_exists(rel) and _missing_or_empty(rel):
            print(f"  [GIT] refuse delete {rel} — restoring HEAD copy")
            _git("checkout", "HEAD", "--", rel, check=False)
            continue
        if _blocked_placeholder(rel):
            if _head_translation_usable(rel):
                print(f"  [GIT] refuse placeholder {rel} — restoring HEAD copy")
                _git("checkout", "HEAD", "--", rel, check=False)
            else:
                print(f"  [GIT] refuse placeholder {rel}")
                if not _head_blob_exists(rel):
                    (ROOT_DIR / rel).unlink(missing_ok=True)
            continue
        safe.append(rel)
    return safe


def _commit_translation_rels(rels: list[str]) -> bool:
    rels = _rels_without_deletions(rels)
    if not rels:
        return True
    try:
        _git("add", "--", *rels)
        if _git("diff", "--cached", "--quiet", check=False).returncode == 0:
            return True
        msg = f"description: translate {len(rels)} file(s) via Cursor SDK [skip ci]"
        _git("commit", "-m", msg)
        return True
    except subprocess.CalledProcessError as e:
        err = (e.stderr or b"").decode().strip()[:200]
        print(f"  [GIT ERROR] commit: {err or e}")
        return False


def _sync_after_rejected_push(branch: str, rels: list[str]) -> list[str] | None:
    """
    Undo the just-failed commit, sync to origin/<branch>, return paths still
    missing upstream. Concurrent translate jobs often race on the same files.
    """
    saved: dict[str, bytes] = {}
    for rel in rels:
        path = ROOT_DIR / rel
        if path.is_file() and path.stat().st_size > 0:
            saved[rel] = path.read_bytes()

    _git("rebase", "--abort", check=False)
    if _git("reset", "--mixed", "HEAD~1", check=False).returncode != 0:
        print("  [GIT ERROR] could not undo local commit after rejected push")
        return None

    for rel in rels:
        path = ROOT_DIR / rel
        if path.is_file():
            path.unlink()

    if _git("fetch", "origin", branch, check=False).returncode != 0:
        print(f"  [GIT ERROR] fetch origin/{branch} failed")
        return None
    if _git("merge", "--ff-only", f"origin/{branch}", check=False).returncode != 0:
        if _git("reset", "--hard", f"origin/{branch}", check=False).returncode != 0:
            print(f"  [GIT ERROR] could not sync to origin/{branch}")
            return None

    still: list[str] = []
    for rel in rels:
        if _origin_file_nonempty(branch, rel):
            print(f"  [GIT] {rel} already on origin/{branch} — skip")
            continue
        content = saved.get(rel)
        if not content or not content.strip():
            print(f"  [GIT] {rel} missing after sync — drop")
            continue
        path = ROOT_DIR / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        still.append(rel)
    return still


def git_commit_and_push_translations(paths: list[Path], branch: str) -> bool:
    """Commit+push translation files. False ⇒ caller should exit so CI Final can save."""
    if not paths:
        return True
    discard_non_translations(paths)
    rels = [str(p.relative_to(ROOT_DIR)) for p in paths if p.is_file()]
    if not rels:
        return True
    if not _commit_translation_rels(rels):
        return False

    for attempt in range(1, 6):
        try:
            _git("push", "origin", f"HEAD:{branch}")
            print(f"  [GIT] committed+pushed {len(rels)} file(s) → {branch}")
            return True
        except subprocess.CalledProcessError as e:
            err = (e.stderr or b"").decode().strip()
            if attempt >= 5:
                print(f"  [GIT ERROR] push failed after 5 retries: {err[:200]}")
                _git("reset", "HEAD~1", check=False)
                return False
            if any(k in err for k in ("rejected", "fetch first", "non-fast-forward")):
                print(
                    f"  [GIT] push rejected (attempt {attempt}/5), "
                    f"syncing with origin/{branch} ..."
                )
                still = _sync_after_rejected_push(branch, rels)
                if still is None:
                    return False
                if not still:
                    print("  [GIT] remote already has all files — ok")
                    return True
                rels = still
                if not _commit_translation_rels(rels):
                    return False
            elif any(
                k in err
                for k in ("408", "RPC failed", "unexpected disconnect", "timed out")
            ):
                wait = 5 * attempt
                print(f"  [GIT] push timeout, retrying in {wait}s ...")
                time.sleep(wait)
            else:
                print(f"  [GIT ERROR] push: {err[:200]}")
                _git("reset", "HEAD~1", check=False)
                return False
    return False


def _file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def snapshot_lang_hashes(owner: str, repo: str, langs: list[str]) -> dict[str, str]:
    """Content hashes of existing target files (used to detect --force no-ops)."""
    out: dict[str, str] = {}
    for code in langs:
        path = lang_path(owner, repo, code)
        if path.is_file() and path.stat().st_size > 0:
            out[code] = _file_sha256(path)
    return out


def collect_results(
    owner: str,
    repo: str,
    langs: list[str],
    *,
    force: bool,
    before_hashes: dict[str, str],
) -> tuple[list[str], list[str]]:
    ok: list[str] = []
    bad: list[str] = []
    for code in langs:
        path = lang_path(owner, repo, code)
        text = _read_text(path)
        if path.is_file() and path.stat().st_size > 0 and not _is_placeholder_text(text):
            # --force must actually rewrite; stale pre-existing files are failure.
            if force and code in before_hashes and _file_sha256(path) == before_hashes[code]:
                print(
                    f"  FAILED {code}: file unchanged after --force "
                    f"({path.relative_to(ROOT_DIR)})"
                )
                bad.append(code)
            else:
                ok.append(code)
        else:
            bad.append(code)
            if _is_placeholder_text(text):
                print(
                    f"  FAILED {code}: placeholder is not a translation "
                    f"({path.relative_to(ROOT_DIR)})"
                )
            elif path.is_file() and path.stat().st_size == 0:
                path.unlink()
                print(f"  removed empty stub {path.relative_to(ROOT_DIR)}")
    return ok, bad


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Translate description_en.txt via Cursor SDK (agent)"
    )
    parser.add_argument(
        "--repos",
        nargs="*",
        default=None,
        help="Only process these owner/repo slugs (default: all needing work)",
    )
    parser.add_argument(
        "--repos-env",
        type=str,
        default="",
        help="Env var name with space-separated owner/repo slugs (preferred in CI)",
    )
    parser.add_argument(
        "--langs",
        type=str,
        default="",
        help="Comma-separated lang codes (default: all supported)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Max repos to process in this run (0 = all)",
    )
    parser.add_argument(
        "--commit-every",
        type=int,
        default=0,
        help="Git commit+push every N successful repos (0 = no auto-commit; CI uses 1)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        default=False,
        help="Re-translate even when target files already exist",
    )
    parser.add_argument(
        "--model",
        type=str,
        default=DEFAULT_MODEL,
        help=f"Cursor SDK model id (default: {DEFAULT_MODEL})",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=False,
        help="Print prompts but do not call the agent",
    )
    parser.add_argument(
        "--list-missing",
        action="store_true",
        default=False,
        help="Only scan and print repos missing translations, then exit",
    )
    args = parser.parse_args()

    if args.limit < 0:
        sys.exit("ERROR: --limit must be >= 0")
    if args.commit_every < 0:
        sys.exit("ERROR: --commit-every must be >= 0")

    langs = parse_lang_codes(args.langs)
    scan_work = list_missing_work(langs, force=args.force)
    print_scan_report(scan_work, langs)
    if args.list_missing:
        return

    from cursor_sdk_agent import get_api_key, run_agent_with_output

    if not args.dry_run:
        get_api_key()

    explicit_repos = args.repos is not None or bool(args.repos_env)
    if args.repos_env:
        pending_slugs = [parse_repo_slug(s) for s in slugs_from_env(args.repos_env)]
    elif args.repos is not None:
        pending_slugs = [parse_repo_slug(s) for s in args.repos]
    else:
        pending_slugs = [(o, r) for o, r, _ in scan_work]

    missing_en = [(o, r) for o, r in pending_slugs if not has_en(o, r)]
    if missing_en:
        print(f"WARNING: {len(missing_en)} repo(s) have no description_en.txt — skipping:")
        for o, r in missing_en[:20]:
            print(f"  - {o}/{r}")
        pending_slugs = [(o, r) for o, r in pending_slugs if has_en(o, r)]

    pending: list[tuple[str, str, list[str]]] = []
    for owner, repo in pending_slugs:
        need = missing_langs_for(owner, repo, langs, force=args.force)
        if need:
            pending.append((owner, repo, need))

    print(f"Model                : {args.model}")
    print(f"Force overwrite      : {args.force}")
    print(f"Pending repos        : {len(pending)}")
    if args.limit:
        pending = pending[: args.limit]
        print(f"Limited to           : {len(pending)}")

    if not pending:
        print("Nothing to do.")
        if explicit_repos and missing_en:
            sys.exit(
                "ERROR: requested repo(s) have no description_en.txt — "
                "nothing to translate."
            )
        return

    ok = fail = 0
    pending_commit: list[Path] = []
    kept_outputs: list[Path] = []
    repos_since_commit = 0
    push_branch = os.environ.get("GIT_PUSH_BRANCH", "main").strip() or "main"
    if args.commit_every:
        print(f"Commit every         : {args.commit_every} (branch={push_branch})")

    def flush_commits() -> None:
        nonlocal pending_commit, repos_since_commit, kept_outputs
        if pending_commit:
            committed = list(pending_commit)
            if not git_commit_and_push_translations(pending_commit, push_branch):
                sys.exit(1)
            pending_commit = []
            # Stop protecting already-pushed files from later agent side-effects.
            committed_set = set(committed)
            kept_outputs = [p for p in kept_outputs if p not in committed_set]
        repos_since_commit = 0

    # Agent occasionally prints Done without writing files (cold-start flake).
    max_attempts = 3

    for i, (owner, repo, need) in enumerate(pending, start=1):
        print(f"\n[{i}/{len(pending)}] {owner}/{repo} → {', '.join(need)}")
        before_hashes = (
            snapshot_lang_hashes(owner, repo, need)
            if args.force and not args.dry_run
            else {}
        )
        if args.dry_run:
            run_agent_with_output(
                build_prompt(owner, repo, need),
                model=args.model,
                dry_run=True,
                cwd=ROOT_DIR,
            )
            ok += 1
            continue

        remaining = list(need)
        code = 0
        bad: list[str] = list(need)
        repo_wrote_paths: list[Path] = []

        for attempt in range(1, max_attempts + 1):
            code, agent_out = run_agent_with_output(
                build_prompt(owner, repo, remaining),
                model=args.model,
                dry_run=False,
                cwd=ROOT_DIR,
            )
            done_ok, done_msg = check_done_line(agent_out, owner, repo)
            if done_ok:
                print(f"  {done_msg}")
            else:
                print(f"  WARNING: {done_msg}")

            wrote, bad = collect_results(
                owner,
                repo,
                remaining,
                force=args.force,
                before_hashes=before_hashes,
            )
            wrote_paths = [lang_path(owner, repo, c) for c in wrote]
            if wrote_paths:
                kept_outputs.extend(wrote_paths)
                repo_wrote_paths.extend(wrote_paths)
                for path in wrote_paths:
                    print(
                        f"  wrote {path.relative_to(ROOT_DIR)} "
                        f"({path.stat().st_size} bytes)"
                    )
            else:
                # Empty run: wrong/missing Done, or echoed correct Done with
                # no writes (same class of flake as Driver-KDtour).
                if done_ok:
                    print(
                        "  note: Done slug matched but no target files "
                        "written — treating as empty run"
                    )
                else:
                    print(
                        "  note: agent Done missing/wrong and wrote no "
                        "target files — treating as empty run"
                    )
            # Drop agent side-effects; keep this run's outputs (+ unpushed batch).
            discard_non_translations(pending_commit + kept_outputs)
            if not bad:
                break
            print(
                f"  missing after attempt {attempt}/{max_attempts}: "
                f"{', '.join(bad)} (agent exit={code})"
            )
            remaining = bad
            if attempt < max_attempts:
                print(f"  retrying {owner}/{repo} for missing langs ...")

        if repo_wrote_paths and args.commit_every:
            pending_commit.extend(repo_wrote_paths)
            repos_since_commit += 1
            if repos_since_commit >= args.commit_every:
                flush_commits()

        if bad:
            print(f"  FAILED langs: {', '.join(bad)} (agent exit={code})")
            fail += 1
        else:
            if code != 0:
                print(f"  note: agent exit={code}, but all target files present — ok")
            ok += 1

    if args.commit_every and not args.dry_run:
        flush_commits()

    print(f"\nSummary: ok={ok} fail={fail}")
    if fail:
        sys.exit(1)
    if explicit_repos and missing_en:
        sys.exit(
            f"ERROR: {len(missing_en)} requested repo(s) had no description_en.txt — "
            "translations were incomplete."
        )


if __name__ == "__main__":
    main()
