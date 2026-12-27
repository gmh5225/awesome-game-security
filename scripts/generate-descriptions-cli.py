#!/usr/bin/env python3
"""
Generate English descriptions for archived repositories using the Cursor SDK.

For each archive/{owner}/{repo}.txt, the Cursor agent:
  1. Reads a bounded prefix of the local archive (README / tree / top sources)
  2. Summarizes what the repo does (3-5 sentences, plain English)
  3. Writes description/{owner}/{repo}/description_en.txt

Unlike generate-descriptions.py (Cloud Agents API), this drives the local
Cursor SDK runtime (``cursor-sdk`` Python package).

Prerequisites:
    python3 -m pip install 'cursor-sdk>=1.0.26'
    export CURSOR_API_KEY=<your key from https://cursor.com/settings>

Usage:
    python scripts/generate-descriptions-cli.py                  # fill all missing
    python scripts/generate-descriptions-cli.py --list-missing   # scan only
    python scripts/generate-descriptions-cli.py --repos owner/repo other/repo
    DESC_REPOS="owner/repo" python scripts/generate-descriptions-cli.py --repos-env DESC_REPOS
    python scripts/generate-descriptions-cli.py --limit 5
    python scripts/generate-descriptions-cli.py --model auto
    python scripts/generate-descriptions-cli.py --dry-run
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from cursor_sdk_agent import DEFAULT_MODEL, get_api_key, run_agent
from description_paths import archive_path, description_en_path, normalize_repo_slug

ROOT_DIR = Path(__file__).resolve().parent.parent
ARCHIVE_DIR = ROOT_DIR / "archive"
DESC_DIR = ROOT_DIR / "description"

# Archives can be tens of MB; only ask the agent to read a bounded prefix.
ARCHIVE_READ_BYTES = 200_000
# Per-agent wall clock is unbounded; GitHub-hosted jobs still cap at ~6h.
# GitHub owner/repo character set (reject shell metacharacters early).
REPO_SLUG_RE = re.compile(r"^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$")
DESC_EN_KEEP_RE = re.compile(r"^description/[^/]+/[^/]+/description_en\.txt$")


def list_archived_repos() -> list[tuple[str, str]]:
    repos: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    if not ARCHIVE_DIR.is_dir():
        return repos
    for owner_dir in sorted(ARCHIVE_DIR.iterdir()):
        if not owner_dir.is_dir():
            continue
        for txt in sorted(owner_dir.glob("*.txt")):
            owner, repo = normalize_repo_slug(owner_dir.name, txt.stem)
            key = (owner.lower(), repo.lower())
            if key in seen:
                continue
            seen.add(key)
            repos.append((owner, repo))
    return repos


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
    """Read space/newline-separated owner/repo slugs from an env var (CI-safe)."""
    raw = os.environ.get(var_name, "")
    return [tok for tok in raw.replace("\n", " ").split(" ") if tok]


def _read_text(path: Path) -> str:
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def _is_placeholder_text(text: str) -> bool:
    normalized = " ".join(text.strip().split()).lower()
    return normalized in {
        "no description available.",
        "no archive available.",
    }


def _archive_has_project_content(owner: str, repo: str) -> bool:
    """True when the archive prefix actually contains a project, not an empty capture."""
    path = archive_path(owner, repo)
    if not path.is_file():
        return False
    if path.stat().st_size >= 1024:
        return True
    head = _read_text(path)[:4000]
    return "README.md" in head and "├──" in head


def needs_description(owner: str, repo: str) -> bool:
    # Treat missing, empty, or placeholder files as needing work when the archive
    # has a project. An empty capture may keep "No archive available."
    owner, repo = normalize_repo_slug(owner, repo)
    path = description_en_path(owner, repo)
    if not path.is_file() or path.stat().st_size == 0:
        return True
    if _is_placeholder_text(_read_text(path)) and _archive_has_project_content(owner, repo):
        return True
    return False


def archive_exists(owner: str, repo: str) -> bool:
    owner, repo = normalize_repo_slug(owner, repo)
    return archive_path(owner, repo).is_file()


def list_missing_descriptions() -> list[tuple[str, str]]:
    """Archives that exist but have no description_en.txt yet."""
    return [(o, r) for o, r in list_archived_repos() if needs_description(o, r)]


def print_scan_report(missing: list[tuple[str, str]]) -> None:
    archived = list_archived_repos()
    print(f"Scan archive/ vs description/")
    print(f"  archived repos      : {len(archived)}")
    print(f"  missing descriptions: {len(missing)}")
    # Machine-readable line for GitHub Actions (must stay exact).
    print(f"MISSING_COUNT={len(missing)}")
    if missing:
        preview = missing if len(missing) <= 50 else missing[:50]
        for owner, repo in preview:
            print(f"  - {owner}/{repo}")
        if len(missing) > 50:
            print(f"  ... and {len(missing) - 50} more")


def build_prompt(owner: str, repo: str) -> str:
    owner, repo = normalize_repo_slug(owner, repo)
    archive_rel = f"archive/{owner}/{repo}.txt"
    output_rel = f"description/{owner}/{repo}/description_en.txt"
    return f"""\
You are summarizing one archived GitHub repository for the awesome-game-security curated list.

Repository: {owner}/{repo}
Archive file: {archive_rel}
Output file: {output_rel}

Follow these steps exactly:

1. Read ONLY the first {ARCHIVE_READ_BYTES} bytes of the archive file
   (e.g. `head -c {ARCHIVE_READ_BYTES} {archive_rel}`). Do NOT load the whole file.
2. From that prefix, identify:
   - What the project is / does
   - Primary programming language(s)
   - Key features, techniques, or tools
   - Target audience / use case (game security, anti-cheat, reverse engineering, etc.)
3. Create parent directories if needed (`mkdir -p description/{owner}/{repo}`).
4. Write a plain-English description of 3–5 sentences to {output_rel}:
   - Plain text only (no markdown, no headers, no bullet points)
   - First sentence: what the project is / does
   - Remaining sentences: key features, technologies, and primary use case
   - Do NOT include the repo URL or owner/repo slug in the text
5. Write a single line "No archive available." only when the archive file is
   missing, empty, or its prefix has no README and no source files. If a README
   or source files are present, summarize them. Never replace an existing real
   summary with that placeholder line.

Hard constraints:
- ONLY modify/create {output_rel}
- Do NOT run git, gh, push, commit, or touch any other paths
- When finished, print one line: Done: {owner}/{repo}
"""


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


def discard_non_description_en(keep: list[Path] | None = None) -> None:
    """Drop agent side-effects; only preserve the description_en.txt paths we intend to commit."""
    keep_set = {str(p.relative_to(ROOT_DIR)) for p in (keep or [])}
    proc = _git("ls-files", "-m", "-o", "--exclude-standard", check=False)
    for line in proc.stdout.decode().splitlines():
        rel = line.strip()
        if not rel:
            continue
        # CI sparse checkouts materialize only target archives; never delete them.
        if rel.startswith("archive/"):
            continue
        if DESC_EN_KEEP_RE.match(rel):
            # Revert other repos' description edits; keep only this commit batch.
            # A kept path must still be a non-empty file. If the agent deleted
            # one, put the HEAD blob back instead of committing the deletion.
            if rel not in keep_set or _missing_or_empty(rel):
                if rel in keep_set and _head_blob_exists(rel):
                    print(f"  [GIT] restore deleted description {rel}")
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


def _head_text(rel: str) -> str:
    shown = _git("show", f"HEAD:{rel}", check=False)
    if shown.returncode != 0:
        return ""
    return shown.stdout.decode(errors="replace")


def _placeholder_over_real_archive(rel: str) -> bool:
    """Reject 'No archive available.' when the local archive has a project."""
    if not rel.endswith("/description_en.txt"):
        return False
    if not _is_placeholder_text(_read_text(ROOT_DIR / rel)):
        return False
    parts = rel.split("/")
    if len(parts) != 4 or parts[0] != "description":
        return False
    return _archive_has_project_content(parts[1], parts[2])


def _rels_without_deletions(rels: list[str]) -> list[str]:
    """Never stage a deletion, an emptied file, or a placeholder over a real archive."""
    safe: list[str] = []
    for rel in rels:
        if _head_blob_exists(rel) and _missing_or_empty(rel):
            print(f"  [GIT] refuse delete {rel} — restoring HEAD copy")
            _git("checkout", "HEAD", "--", rel, check=False)
            continue
        if _placeholder_over_real_archive(rel):
            head = _head_text(rel)
            if head.strip() and not _is_placeholder_text(head):
                print(f"  [GIT] refuse placeholder {rel} — restoring HEAD copy")
                _git("checkout", "HEAD", "--", rel, check=False)
            else:
                print(f"  [GIT] refuse placeholder {rel}")
                if not _head_blob_exists(rel):
                    (ROOT_DIR / rel).unlink(missing_ok=True)
            continue
        safe.append(rel)
    return safe


def _commit_en_rels(rels: list[str]) -> bool:
    rels = _rels_without_deletions(rels)
    if not rels:
        return True
    try:
        _git("add", "--", *rels)
        if _git("diff", "--cached", "--quiet", check=False).returncode == 0:
            return True
        msg = f"description: add {len(rels)} summary(ies) via Cursor SDK [skip ci]"
        _git("commit", "-m", msg)
        return True
    except subprocess.CalledProcessError as e:
        err = (e.stderr or b"").decode().strip()[:200]
        print(f"  [GIT ERROR] commit: {err or e}")
        return False


def _sync_after_rejected_push(branch: str, rels: list[str]) -> list[str] | None:
    """
    Undo the just-failed commit, fast-forward to origin/<branch>, and return
    only paths that are still missing upstream.

    Concurrent fill/archive jobs often add the same description_en.txt; an
    add/add rebase conflict means the remote already won — treat as success.
    Returns None on hard sync failure.
    """
    # Stash bytes first: sync may overwrite/remove same paths.
    saved: dict[str, bytes] = {}
    for rel in rels:
        path = ROOT_DIR / rel
        if path.is_file() and path.stat().st_size > 0:
            saved[rel] = path.read_bytes()

    _git("rebase", "--abort", check=False)
    if _git("reset", "--mixed", "HEAD~1", check=False).returncode != 0:
        print("  [GIT ERROR] could not undo local commit after rejected push")
        return None

    # Clear local copies so ff-merge / hard-reset cannot be blocked by them.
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


def git_commit_and_push_en(paths: list[Path], branch: str) -> bool:
    """Commit+push description_en.txt files. False ⇒ caller should exit so CI Final can save."""
    if not paths:
        return True
    discard_non_description_en(paths)
    rels = [str(p.relative_to(ROOT_DIR)) for p in paths if p.is_file()]
    if not rels:
        return True
    if not _commit_en_rels(rels):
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
                if not _commit_en_rels(rels):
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


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate repo descriptions via Cursor SDK (agent)"
    )
    parser.add_argument(
        "--repos",
        nargs="*",
        default=None,
        help="Only process these owner/repo slugs (default: all missing)",
    )
    parser.add_argument(
        "--repos-env",
        type=str,
        default="",
        help="Env var name with space-separated owner/repo slugs (preferred in CI)",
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
        "--skip-existing",
        action="store_true",
        default=True,
        help="Skip repos that already have description_en.txt (default: on)",
    )
    parser.add_argument(
        "--no-skip-existing",
        dest="skip_existing",
        action="store_false",
        help="Re-generate descriptions even if they exist",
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
        help="Only scan archive/ vs description/ and print missing repos, then exit",
    )
    args = parser.parse_args()

    if args.limit < 0:
        sys.exit("ERROR: --limit must be >= 0")
    if args.commit_every < 0:
        sys.exit("ERROR: --commit-every must be >= 0")

    # Default path (no --repos / --repos-env): fill every archive that lacks a description.
    scan_missing = list_missing_descriptions()
    print_scan_report(scan_missing)
    if args.list_missing:
        return

    if not args.dry_run:
        get_api_key()  # fail fast if missing

    # Explicit repo list (CLI args or CI env) must NOT fall back to "all missing".
    # Empty --repos / empty env ⇒ nothing to do (avoids accidental full backfill).
    explicit_repos = args.repos is not None or bool(args.repos_env)
    if args.repos_env:
        pending = [parse_repo_slug(s) for s in slugs_from_env(args.repos_env)]
    elif args.repos is not None:
        pending = [parse_repo_slug(s) for s in args.repos]
    else:
        # Manual / backfill default: only repos present in archive/ but not description/
        pending = list(scan_missing) if args.skip_existing else list_archived_repos()

    missing_archive = [(o, r) for o, r in pending if not archive_exists(o, r)]
    if missing_archive:
        print(f"WARNING: {len(missing_archive)} repo(s) have no archive yet — skipping them:")
        for o, r in missing_archive[:20]:
            print(f"  - {o}/{r}")
        pending = [(o, r) for o, r in pending if archive_exists(o, r)]

    if explicit_repos and args.skip_existing:
        pending = [(o, r) for o, r in pending if needs_description(o, r)]

    print(f"Model                : {args.model}")
    print(f"Pending descriptions : {len(pending)}")
    if args.limit:
        pending = pending[: args.limit]
        print(f"Limited to           : {len(pending)}")

    if not pending:
        print("Nothing to do.")
        # Explicit CI lists must not silently succeed when archives never landed
        # (archive-repos.py exits 0 even if every repo failed).
        if explicit_repos and missing_archive:
            sys.exit(
                "ERROR: requested repo(s) have no archive on disk — "
                "nothing to describe. Check the archive job logs."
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
            if not git_commit_and_push_en(pending_commit, push_branch):
                sys.exit(1)
            pending_commit = []
            # Stop protecting already-pushed files from later agent side-effects.
            committed_set = set(committed)
            kept_outputs = [p for p in kept_outputs if p not in committed_set]
        repos_since_commit = 0

    for i, (owner, repo) in enumerate(pending, start=1):
        owner, repo = normalize_repo_slug(owner, repo)
        print(f"\n[{i}/{len(pending)}] {owner}/{repo}")
        prompt = build_prompt(owner, repo)
        code = run_agent(prompt, model=args.model, dry_run=args.dry_run, cwd=ROOT_DIR)
        out = description_en_path(owner, repo)
        if args.dry_run:
            ok += 1
            continue
        # Prefer the artifact: agent may write the file then exit non-zero.
        if (
            out.is_file()
            and out.stat().st_size > 0
            and not (
                _is_placeholder_text(_read_text(out))
                and _archive_has_project_content(owner, repo)
            )
        ):
            print(f"  wrote {out.relative_to(ROOT_DIR)} ({out.stat().st_size} bytes)")
            if code != 0:
                print(f"  note: agent exit={code}, but description file is present — counting as ok")
            ok += 1
            kept_outputs.append(out)
            # Drop agent side-effects; keep this run's outputs (+ unpushed commit batch).
            discard_non_description_en(pending_commit + kept_outputs)
            if args.commit_every:
                pending_commit.append(out)
                repos_since_commit += 1
                if repos_since_commit >= args.commit_every:
                    flush_commits()
        else:
            if (
                out.is_file()
                and _is_placeholder_text(_read_text(out))
                and _archive_has_project_content(owner, repo)
            ):
                print(
                    "  FAILED placeholder despite archive content "
                    f"({out.relative_to(ROOT_DIR)})"
                )
            else:
                print(f"  FAILED (exit={code}, exists={out.is_file()})")
            # Remove empty stubs so the next run still sees this repo as missing.
            if out.is_file() and out.stat().st_size == 0:
                out.unlink()
                print(f"  removed empty stub {out.relative_to(ROOT_DIR)}")
            fail += 1
            # Still scrub side-effects from the failed agent run.
            discard_non_description_en(pending_commit + kept_outputs)

    if args.commit_every and not args.dry_run:
        flush_commits()

    print(f"\nSummary: ok={ok} fail={fail}")
    if fail:
        sys.exit(1)
    # Partial archive loss on an explicit list: still fail so CI is red.
    if explicit_repos and missing_archive:
        sys.exit(
            f"ERROR: {len(missing_archive)} requested repo(s) had no archive — "
            "descriptions were incomplete."
        )


if __name__ == "__main__":
    main()
