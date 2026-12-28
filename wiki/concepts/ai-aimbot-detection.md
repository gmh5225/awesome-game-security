---
title: AI Aimbot Detection
kind: concept
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/skills/anti-cheat.md
  - wiki/sources/descriptions/mishka-sit2002__CS2-Hybrid-AntiCheat-Proposal.md
  - wiki/sources/descriptions/llsgllsg__Minecraft_AntiCheatAI.md
  - wiki/sources/descriptions/lkeai2007__yolov5_PUBG.md
  - wiki/sources/descriptions/lehmenkuehler__camera-triggerbot.md
  - wiki/sources/descriptions/gmh5225__OpenCV-SmartAimBot.md
  - wiki/sources/descriptions/gmh5225__ClickPic.md
  - wiki/sources/descriptions/gmh5225__BattleriteBot.md
  - wiki/sources/descriptions/gmh5225__Auto_Simulated_Universe.md
  - wiki/sources/descriptions/karola3vax__CS2AC.md
  - wiki/sources/descriptions/ViTaminza__plugify-cs2ac.md
  - wiki/sources/descriptions/pandathebeasty__cs2-AntiCheat.md
  - wiki/sources/descriptions/jakobfriedl__usb-monitor-bof.md
  - wiki/sources/descriptions/gmh5225__anti-cheat.md
  - wiki/sources/descriptions/rafalimma__ModelAnti-Cheat.md
  - wiki/sources/descriptions/gmh5225__Ark.md
  - wiki/sources/descriptions/gmh5225__AI-FPS-b00m-h3adsh0t.md
  - wiki/sources/descriptions/Hellonihaohh__yolo-v8s.md
  - wiki/sources/descriptions/Hellonihaohh__yolo-v8m.md
  - wiki/sources/descriptions/dungnotnull__game-cheating-exploit-detection-agent-skill.md
  - wiki/sources/descriptions/dqforgive-sudo__pubg-ai-yolov4.md
  - wiki/sources/descriptions/chrisgdt__DELBOT-Mouse.md
  - wiki/sources/descriptions/Zurek0x__NuremX.md
  - wiki/sources/descriptions/YouNeverKnow00__Rust-Auto-Weapon-Detection-OpenCV-Example.md
  - wiki/sources/descriptions/gravemaulr__MLAntiCheat.md
  - wiki/sources/descriptions/RootKit-Org__AI-Aimbot.md
  - wiki/sources/descriptions/ai-aimbot__AIMr.md
  - wiki/sources/descriptions/Passer1072__RookieAI_yolov8.md
  - wiki/sources/descriptions/Leksa667__YOLOv8-Overlay-CS2.md
  - wiki/sources/descriptions/AMXZzzz__SF_TRT_61.md
  - wiki/sources/descriptions/Fragmentaim__Auto_aim.md
  - wiki/sources/descriptions/Miffyli__gan-aimbots.md
  - wiki/sources/descriptions/LaihoE__DLAC.md
  - wiki/sources/descriptions/Driw0x__CS2Guard.md
  - wiki/sources/descriptions/87andrewh__DeepAimDetector.md
  - wiki/sources/descriptions/oykuoner__YAACS-AntiCheat.md
  - wiki/sources/descriptions/magicnothief__cs2-overwatch.md
  - wiki/sources/descriptions/gjones01__NullCS.md
  - wiki/sources/descriptions/AbdulAmi09__SentinelAntiCheat.md
  - wiki/sources/descriptions/MaksymSakundiak__chess-anti-cheat.md
  - wiki/sources/descriptions/prob1st__chess-sentinel.md
  - wiki/sources/descriptions/Alexramirezzz__TFG-AntiCheat-ServerSide.md
  - wiki/sources/descriptions/voilecx__eigen.md
  - wiki/sources/descriptions/katze225__PowerAC.md
  - wiki/sources/descriptions/wepposs__WepAC.md
  - wiki/sources/descriptions/korpys667__MKAC.md
  - wiki/sources/descriptions/korpys667__FoxAC.md
  - wiki/sources/descriptions/aethelreborn__minecraft-anticheat-docs.md
  - wiki/sources/descriptions/AyanokojiKiyotaka2010__AntiCheatDetector.md
  - wiki/sources/descriptions/AODOJUST__gomoku-anti-cheat-detector.md
  - wiki/sources/descriptions/NetVar1337__apex-anticheat-lab.md
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/ahuhu789__pubg-bigdata-analytics.md
  - wiki/sources/descriptions/eysang-blip__pubg-match-pipeline.md
  - wiki/sources/descriptions/ressiws__AegisAC.md
  - wiki/sources/descriptions/mihaigsm2003__CS2-AntiCheat.md
  - wiki/sources/descriptions/AadityaPokhriyal__Ban-Hammer.md
  - wiki/sources/descriptions/ThatKidGlitchy__chess-hacks.md
  - wiki/sources/descriptions/Coding-With-SouRav__Chess-Cheater.md
  - wiki/sources/descriptions/gobgolaxi__OculusAI.md
  - wiki/sources/descriptions/essensha__cs2-anti-cheat-ml-research.md
  - wiki/sources/descriptions/jawaadalah__inputseal.md
  - wiki/sources/descriptions/elijoewashacked-pixel__VyxAntiCheat.md
  - wiki/sources/descriptions/phugiadang12__aegis-ac.md
  - wiki/sources/descriptions/ScaxeTeam__Scaxe-AntiCheat-OSS.md
  - wiki/sources/descriptions/bvishwesh__AntiCheat-Engine.md
  - wiki/sources/descriptions/PanodManodee__AntiCheat-with-XGBoost.md
  - wiki/sources/descriptions/Shri-abi__anti-cheat-aimbot-reanalysis.md
  - wiki/sources/descriptions/KrTeaparty__FPS_game_cheat_detection.md
  - wiki/sources/descriptions/Lunat1q__PatNagle.md
  - wiki/sources/descriptions/28errors__tick64.md
  - wiki/sources/descriptions/linn0x__vac-pro.md
  - wiki/sources/descriptions/uzi4you1__Autochess.md
  - wiki/sources/descriptions/lZXGl__pubg-cheater-detection.md
  - wiki/sources/descriptions/truly-tren__ml-anticheat.md
  - wiki/sources/descriptions/MicheleRuscigno__cs2-ai-security.md
  - wiki/sources/descriptions/shywolf91__aos-demo-toolkit.md
  - wiki/sources/descriptions/gyatstian__knightmare.md
updated: 2026-12-28
confidence: medium
---

# AI Aimbot Detection

Detection approaches for **AI visual cheats**—screen capture, computer vision, and hardware or filtered input—that may avoid game-memory access, code injection, and a local cheat driver. Defense leans on behavioral telemetry, server-side replay, and contextual signals; claims require calibration per game, patch, and population. Pair with [[research-rigor]] before treating any feature as class-defining. (source: wiki/sources/skills/anti-cheat.md)

## Threat model

Some pipelines capture frames → run object detection → emit mouse/HID movement on a second PC or via hardware injectors (KMBox, Arduino/Teensy). Legitimate OBS Game Capture, Logitech G HUB, and accessibility tools can produce overlapping signals—**capture alone is not cheat attribution**.

## Client-side and environmental signals

- **Input micro-signatures** — acceleration, correction, quantization, overshoot-and-settle; must be demonstrated against matched human baselines.
- **Engagement timing** — latency distributions depend on capture, inference, frame rate, and hardware; not universal thresholds.
- **Hardware enumeration** — known USB VID/PID (KMBox, Arduino Leonardo, Teensy); mid-session device changes; KMBox Net UDP traffic on LAN. Offensive async BOF samples such as [[usb-monitor-bof]] (`WM_DEVICECHANGE` hotplug telemetry; Conquest; optional NetNTLM coerce via `.url` on storage volumes) illustrate the attach/detach surface those rules monitor. (source: wiki/sources/descriptions/jakobfriedl__usb-monitor-bof.md)
- **Driver context** — known input-filter drivers (e.g. interception.sys), exploitable G HUB versions; contextual only until behavior is established.

## Server-side replay analysis

When telemetry provenance is trusted ([[input-provenance]]), servers can reconstruct aim without local process scans:

- Record per-tick mouse deltas, view angles, fire/damage events at server tick rate.
- Reconstruct crosshair trajectories; define **engagement windows** (time-to-target, overshoot, correction count, hold time before fire).
- Extract temporal features (reaction time, time-to-lock), spatial features (curvature, angular velocity), and engagement-pattern features (FOV-boundary sharpness, target-selection consistency, engagement rate).
- Compare distributions within skill- and context-matched populations—not fixed class rules.

## ML classifiers

Tabular engagement features (reaction time, curvature stats, dx/dy correlation, delta entropy, session aggregates) suit gradient-boosted trees; raw `(dx, dy, dt)` sequences suit 1D-CNN/LSTM offline analysis. Training needs confirmed positives, high-skill **hard negatives**, and held-out calibration. Adversaries tune smoothing to evade single features—retrain on new samples and prefer feature combinations over fixed thresholds. (source: wiki/sources/skills/anti-cheat.md)

## Corpus examples

- [[cs2ac]] — CS2 Metamod:Source server plugin; ~17 behavioral modules for aimbot/aimlock/silent aim/movement/input abuse on dedicated servers (no client install)
- [[mihaigsm2003-cs2-anticheat]] — mihaigsm2003 Metamod:Source CS2 plugin; eighteen configurable server-side modules for aim assistance, trigger/silent aim, movement/subtick abuse, invalid cvars/inputs, and DLL-related client events via Source 2 hooks, detours, movement analysis, and client cvar queries—dedicated-server rule classes without client install (source: wiki/sources/descriptions/mihaigsm2003__CS2-AntiCheat.md)
- [[plugify-cs2ac]] — ViTaminza Plugify/s2sdk port of [[cs2ac]]; server-side usercmd/movement/aim/shot/input-history and client-cvar analysis via Polyhook `libserver.so` detours and s2sdk hooks; rule-based aimbot/triggerbot/movement classes for dedicated-server operators (source: wiki/sources/descriptions/ViTaminza__plugify-cs2ac.md)
- [[cs2-anticheat-pandathebeasty]] — pandathebeasty CounterStrikeSharp modular server-side rule checks (aimbot snaps, backtrack, bhop, rapid fire, impossible yaw, no-recoil, UserCmdRate, AntiDLL gamedata hooks) with per-module JSON log/kick/ban for community/competitive dedicated servers (source: wiki/sources/descriptions/pandathebeasty__cs2-AntiCheat.md)
- [[aegis-ac-cs2]] — ressiws SwiftlyS2 CS2 server plugin; trajectory/angle heuristics with sub-tick user-command correlation and weapon-fire→damage pairing; sliding-window evidence before sanctions—client-free dedicated-server aim telemetry (source: wiki/sources/descriptions/ressiws__AegisAC.md)
- [[waldo]] — CS2 deep-learning triggerbot/aimbot detection (user-trained model)
- [[cs2-hybrid-anticheat-proposal]] — CS2 hybrid AC proposal (ML + Glicko-2 Overwatch judges, honeypot entities, shadow monitoring; Python PoC)
- [[aimbot-detection-prototype]] — clip + live-window prototype
- [[delbot-mouse]] — deep learning human-vs-bot mouse movement classifier (Bureau404 internship; University of Mons; Detection:triggerbot & aimbot; chrisgdt)
- [[pine]] — neural-network aim/trigger research (CS:GO / Fortnite / Overwatch)
- [[human-mouse-movement]] — offensive human-like movement (informs baseline design)
- [[maplestory-worlds-automation]] — title-specific YOLO automation
- [[yolov5-pubg]] — PUBG YOLOv5 object-detection / modding (Python; offensive CV pipeline)
- [[yolo-v8s]] — PUBG YOLOv8s pretrained weights-only distribution (Hellonihaohh; license + compressed model artifact; no README or train/infer scripts; downstream game CV; cheat / PUBG yolo dataset)
- [[yolo-v8m]] — PUBG YOLOv8m pretrained weights-only distribution (Hellonihaohh; license + split compressed model artifact; no training/inference codebase; downstream detection-based game automation research; cheat / PUBG yolo dataset)
- [[pubg-ai-yolov4]] — PUBG YOLOv4/Darknet object detection (Darknet; screenshot-trained; YOLOv4-tiny/YOLOv7 configs; label tools; image/video scripts; dqforgive-sudo)
- [[camera-triggerbot]] — camera triggerbot (movement/color around crosshair; no trained model; cheat / triggerbot & aimbot)
- [[opencv-smart-aimbot]] — OpenCV + triggerbot (C++; classical CV; cheat / triggerbot & aimbot; gmh5225)
- [[ai-fps-b00m-h3adsh0t]] — external FPS aimbot (Python/C++; screen capture + YOLO player detection + mouse aim; cheat / Neural Network; gmh5225)
- [[ai-aimbot]] — RootKit-Org YOLOv5 screen-capture aimbot (Conda; Fortnite/Rust custom models; detection sensitivity + aim tuning; cheat / Machine Learning YOLOv5)
- [[aimr]] — ai-aimbot Python external CV aimbot (OpenCV + YOLO-style detection; bettercam capture; CustomTkinter CLI/GUI; optional DirectML; triggerbot/recoil/silent aim/prediction/humanized smooth aim; optional Arduino/KMBOX hardware input; evasion-oriented external pipeline; cheat / Machine Learning YOLO) (source: wiki/sources/descriptions/ai-aimbot__AIMr.md)
- [[rookieai-yolov8]] — Passer1072 YOLOv8 Ultralytics FPS aim-assist framework (Python; multi-process capture/inference; PyTorch/TensorRT/ONNX; Win32/Logitech/kmNet input; configurable aim/trigger; cheat / Machine Learning YOLOv8)
- [[yolov8-overlay-cs2]] — Leksa667 CS2 Python real-time overlay (YOLOv8 ONNX via ONNX Runtime; mss capture; Pygame + Win32 transparent topmost overlay; optional CUDA, confidence filter, hotkeys, smooth aim-assist; computer-vision cheat prototyping + AC research; cheat / game:cs2 [YOLOv8 in CS2])
- [[auto-aim]] — Fragmentaim C++ real-time AI aiming assistant core (DXGI Desktop Duplication capture; YOLO via ONNX Runtime/TensorRT; OpenCV; driver-level mouse simulation; CV game-automation research; DXGI + TensorRT + driver-level input)
- [[sf-trt-61]] — AMXZzzz Windows C++ computer-vision aiming framework (DXGI capture; OpenCV; ImGui; TensorRT + DirectML/ONNX; YOLO-style models; PID/FOV movement + trigger logic; multiple input injection; AI game automation + AC evasion research; cheat / Machine Learning YOLO)
- [[gan-aimbots]] — Miffyli academic ML-aimbot research repo (Python; ViZDoom FPS scenarios; data collection, GAN-aimbot training/evaluation, classifier plots, experiment orchestration; reproduces published pipelines with shared GAN-group parameters; offensive + defensive aimbot ML research; cheat / Machine Learning)
- [[anti-cheat-aimbot-reanalysis]] — Shri-abi offline defensive reanalysis of published GAN-Aimbots ViZDoom Zenodo recordings; PyTorch VACNet-style two-layer shot-window scorer (yaw/pitch deltas + hit flags); device-group train/calibration/held-out splits; episode/shot thresholds from held-aside human play—no live cheat client; leakage-aware GAN-aimbot detector benchmark (Anti Cheat / Machine Learning) (source: wiki/sources/descriptions/Shri-abi__anti-cheat-aimbot-reanalysis.md)
- [[cs2-ai-security]] — MicheleRuscigno modular, end-to-end Counter-Strike 2 game security research suite evaluating offensive and defensive video-layer countermeasures (such as per-frame PGD blinding, randomized targeted PGD hallucinations/honeypots, and defensive feature squeezing/luminance-based adaptive filtering) against pixel-only vision-based aimbots (source: wiki/sources/descriptions/MicheleRuscigno__cs2-ai-security.md)
- [[dlac]] — LaihoE CS:GO demo-analysis anti-cheat package (Python inference + Go demo parser; ONNX models; per-shot suspicious-aim prediction; terminal/CSV/in-memory export; tunable confidence thresholds; replay-based behavioral detection research; Anti Cheat / Machine Learning)
- [[cs2guard]] — Driw0x CS2 ML behavioral cheat detection from demo parsing (Python; tick-level aim/tracking/reaction-time features; CS2CD dataset adapters; anomaly + supervised models; visualization/tests; goal of real-time server-side AC without client scans; Anti Cheat / Machine Learning) (source: wiki/sources/descriptions/Driw0x__CS2Guard.md)
- [[ban-hammer]] — AadityaPokhriyal CS2 behavioural ML cheat detector from match stats (Python/Jupyter; Parquet tick + JSON event logs; K/D, headshot rate, speed, accuracy penalties, contextual kill ratios; sklearn/XGBoost with group-aware validation and threshold tuning; serialized models on held-out matches; statistics-first aimbot/spinbot research without client hooks; Anti Cheat / Machine Learning) (source: wiki/sources/descriptions/AadityaPokhriyal__Ban-Hammer.md)
- [[pubg-bigdata-analytics]] — ahuhu789 PUBG big-data pipeline (PySpark cleanse + Spark SQL match analytics, MLlib K-Means + game-physics rule flags, Parquet → Cassandra, Streamlit ranked alerts; offline/server-side batch research; Anti Cheat / batch ML) (source: wiki/sources/descriptions/ahuhu789__pubg-bigdata-analytics.md)
- [[pubg-match-pipeline]] — eysang-blip PUBG official match API → SQLite pipeline (Python; rate-limit-aware JSON ingest; nine-check quality gate; SQL z-score/headshot outlier ranking for manual review; public match summaries only; Anti Cheat / Open Source Anti Cheat System) (source: wiki/sources/descriptions/eysang-blip__pubg-match-pipeline.md)
- [[pubg-cheater-detection]] — lZXGl PUBG end-to-end ML & rule-based pipeline (XGBoost/LightGBM/Decision Trees/Random Forests + fifteen domain rule checks; TreeSHAP feature explanation; dark-themed FastAPI web UI for single-player scanning and bulk CSV triage; game security analyst/triage target; Anti Cheat / Machine Learning) (source: wiki/sources/descriptions/lZXGl__pubg-cheater-detection.md)
- [[aegis-ac-fps]] — phugiadang12 multiplayer-FPS server stack (Python FastAPI JSONL/UDP collector → SQLite; explainable turn/hit/headshot-rate rules + honeypot simulators; Claude SOC analyst case triage before delayed ban waves; React ops dashboard; no client driver or memory reads; Anti Cheat / Open Source Anti Cheat System) (source: wiki/sources/descriptions/phugiadang12__aegis-ac.md)
- [[deepaimdetector]] — 87andrewh SourceTV demo LSTM prototype (Go demo parser → view-angle delta + crosshair-to-target angular features around attack events; Python notebooks; classifies legit-aimbot-assisted gunfights; research experiment; Anti Cheat / Deep Learning) (source: wiki/sources/descriptions/87andrewh__DeepAimDetector.md)
- [[yaacs-anticheat]] — oykuoner CS2 demo pitch/yaw telemetry research pipeline (Python; demoparser2 HLTV parsing; 100-tick spatiotemporal features from Fitts' Law + Minimum Jerk Model; heuristic rule engine vs Random Forest; synthetic + real datasets for honest/pro/aimbot/humanised-evasion profiles; privacy-preserving server-side aimbot detection without client memory probes; Anti Cheat / Machine Learning) (source: wiki/sources/descriptions/oykuoner__YAACS-AntiCheat.md)
- [[cs2-overwatch]] — magicnothief CPU-friendly offline CS2 demo review pipeline (Python; hard rules + ray-cast visibility + CS2CD-trained ML behavior scoring + calibrated suspicion tiers; optional local LLM evidence summaries via llama.cpp; browser UI + CLI; ONNX inference; optional YOLO vision cross-checks; privacy-preserving local review; Anti Cheat / Analysis Framework) (source: wiki/sources/descriptions/magicnothief__cs2-overwatch.md)
- [[fps-game-cheat-detection]] — KrTeaparty reproducible FPS **match-video** cheat/bot detection (I3D on HUD-masked frames; RTFM/MGFN/UR-DMU baselines; match-level metrics and temporal localization; HUD/overlay leakage audits with planted cues and same-match control players; human-review-oriented false-positive control; Anti Cheat / Machine Learning) (source: wiki/sources/descriptions/KrTeaparty__FPS_game_cheat_detection.md)
- [[nullcs]] — gjones01 offline CS2 demo research pipeline (Python; demoparser2/awpy per-engagement windows; 1D-CNN on aim/mouse/visibility/timing ticks + XGBoost over ~450 player features for lobby rankings with evidence tables; Next.js + FastAPI-style worker; human-review-first—not production AC; Anti Cheat / Analysis Framework) (source: wiki/sources/descriptions/gjones01__NullCS.md)
- [[vac-pro]] — linn0x Counter-Strike 2 offline demo (.dem) replay triage and gunplay mechanics toolkit; analyzes Source 2 3D ray-capsule geometry, sub-tick USB HID mouse logs, and per-observer spotted masks through eight orthogonal detection channels with Syte-80M and AntiCheatPT_256 deep learning models and a Gradio dashboard (source: wiki/sources/descriptions/linn0x__vac-pro.md)
- [[sentinel-anticheat-chess]] — AbdulAmi09 chess integrity platform (Python FastAPI + Next.js; Regan-style move-quality baseline + seven statistical signal layers—complexity, timing, historical play, behavioral/online/environmental cues—fused to explainable risk tiers; Stockfish PGN + Maia human-likeness; optional XGBoost/Isolation Forest; hash-chained audit logging, case management, live monitoring, partner API; human-review-first engine-assistance detection; Anti Cheat / Open Source Anti Cheat System) (source: wiki/sources/descriptions/AbdulAmi09__SentinelAntiCheat.md)
- [[chess-anti-cheat]] — MaksymSakundiak TensorFlow/Keras engine-assistance scorer (move embeddings + bidirectional LSTM + Conv1D + color; Lichess PGN→HDF5 ingest; player-split training; clock-annotation timing/low-variance think-time features; interactive risk-factor explanations; reproducible ML baseline—not federation arbiter workflow; Anti Cheat / Machine Learning) (source: wiki/sources/descriptions/MaksymSakundiak__chess-anti-cheat.md)
- [[chess-sentinel]] — prob1st Chrome MV3 Chess.com extension; local **Bayesian** fusion of six Published-Data API forensic signals (CAPS2 vs Elo, `[%clk]` metronome/engine-toggle timing, win-rate/rating/trust); Shadow DOM HUD; fair-play closure watchlists; public historical stats only—no live board eval or client move assistance (Anti Cheat / Open Source Anti Cheat System) (source: wiki/sources/descriptions/prob1st__chess-sentinel.md)
- [[chess-hacks]] — ThatKidGlitchy **Chess Assist** offensive chess.com userscripts/bookmarklets/extension; live **Stockfish** auto-play, hints, and eval overlays plus a client-side suspicion panel (centipawn loss, accuracy, best-move rate, optional full-game reanalysis)—studies browser engine-assistance abuse and heuristic correlation metrics beside [[chess-sentinel]] (Game:Chess / Cheat) (source: wiki/sources/descriptions/ThatKidGlitchy__chess-hacks.md)
- [[knightmare]] — gyatstian chess.com Tampermonkey userscript; local **Stockfish** WASM in a web worker, evaluation bar, move arrows, and auto-play with humanized timing, variation between near-equal moves, and optional deliberate inaccuracies—a test case for whether pacing, top-move agreement, and accuracy signals survive deliberate imitation of human play (source: wiki/sources/descriptions/gyatstian__knightmare.md)
- [[chess-cheater]] — Coding-With-SouRav Windows external CV assist: OpenCV/mss capture, highlight-based move inference, **python-chess** + **Stockfish** UCI, overlay hints, optional Win32 click injection—off-platform engine assistance without client memory hooks; complements browser [[chess-hacks]] and server-side chess ML on [[chess-anti-cheat]] / [[sentinel-anticheat-chess]] (Game:Chess / Cheat) (source: wiki/sources/descriptions/Coding-With-SouRav__Chess-Cheater.md)
- [[entities/autochess | Autochess]] — uzi4you1 Windows desktop CV assistant: PIL screen capture, OpenCV/NumPy chessboard grid and state tracking, and local Stockfish UCI engine integration to overlay suggested moves directly on target games—completely out-of-process engine-assistance utility without memory manipulation or graphics hooks (source: wiki/sources/descriptions/uzi4you1__Autochess.md)
- [[anticheatdetector]] — AyanokojiKiyotaka2010 TanStack Start chess integrity web app (Cloudflare Workers, Supabase); Chess.com/Lichess PGN sync; configurable engine-depth analysis; dashboard metrics, think-time charts, structured falsifiable-hypothesis workflow (move, timing, history, network, consistency, account); opponent graphs and player trends—online chess analyst triage, not client AC; Anti Cheat / Open Source Anti Cheat System) (source: wiki/sources/descriptions/AyanokojiKiyotaka2010__AntiCheatDetector.md)
- [[gomoku-anti-cheat-detector]] — AODOJUST/Baishen Chrome/Edge browser extension; gomoku.com/papergames.io move capture; local Rapfi WASM replay with optional KataGomo/Rapfi weight backends; 0–100 AI-assistance risk scores from engine agreement, win-rate gaps, sharp-move streaks, and evasion patterns; live overlay, archive viewer, sample-library threshold learning, player blacklist; optional Supabase sync; moderator triage for casual online board play—not official platform rulings; Anti Cheat / Open Source Anti Cheat System) (source: wiki/sources/descriptions/AODOJUST__gomoku-anti-cheat-detector.md)
- [[apex-anticheat-lab]] — NetVar1337 FPS anti-cheat research lab (Python server-side input telemetry; aim kinematics, reaction times, recoil regularity, triggerbot signatures; per-cohort baselines; analyst-review ranking; YARA loader/HWID-spoofer rules; read-only PowerShell host driver/PCIe/vulnerable-driver-blocklist survey; match-integrity SQL; FPS cheat taxonomy + threshold calibration docs; Anti Cheat / Open Source Anti Cheat System) (source: wiki/sources/descriptions/NetVar1337__apex-anticheat-lab.md)
- [[nuremx]] — Apex Legends Python YOLOv5 screen-capture cheat (enemy detection, overlay, aiming; trained weights; no memory hooking; Windows/Linux; Zurek0x; cheat / [AI])
- [[clickpic]] — screen pixel color detection + auto-click (OpenCV + triggerbot; monitors regions for target colors; gmh5225)
- [[rust-auto-weapon-detection-opencv-example]] — Facepunch Rust OpenCV weapon detection sample (C++; color filtering + weapon index mapping; screen-based state recognition; no memory reads; YouNeverKnow00)
- [[battlerite-bot]] — Battlerite arena brawler automation bot (memory or screen recognition; ability casting, targeting, movement; gmh5225)
- [[auto-simulated-universe]] — Honkai: Star Rail Simulated Universe automation bot (screen recognition + input; pathfinding, combat rotation, blessing selection; gmh5225)
- [[patnagle]] — C# and Avalonia UI World of Warcraft visual fishing bot; Win32 capture and simulated mouse/keyboard inputs to hook bobber on color changes without process memory interaction (source: wiki/sources/descriptions/Lunat1q__PatNagle.md)
- [[minecraft-anticheatai]] — Minecraft Paper DeepGuard; ONNX 1D-CNN over server-side behavior sequences (scaffold-bridging focus; BehaviorRecorder + PyTorch training pipeline)
- [[scaxe-anti-cheat-oss]] — ScaxeTeam open **Safetensors** weights **PRC-Open-0.5.5-1M**; ~1M-parameter **Conformer** encoder for batched float32 short-sequence Minecraft temporal behavior features—integrator supplies extraction and policy; CC BY-NC-SA 4.0 research weights (source: wiki/sources/descriptions/ScaxeTeam__Scaxe-AntiCheat-OSS.md)
- [[tfg-anticheat-serverside]] — Alexramirezzz Paper/Spigot **1.18.2** thesis autoclicker defense; labelled sessions from cleaned swing/interact streams; threshold rules vs isolation forest/one-class SVM/ensemble/sequence-CNN baselines with adversarial and lag robustness studies; ONNX off-thread inference and CPS rule fail-safe; auditable low-overhead server timing under man-at-the-end client distrust (source: wiki/sources/descriptions/Alexramirezzz__TFG-AntiCheat-ServerSide.md)
- [[tick64]] — 28errors server-side AI anti-cheat for CS2; processes 64-tick gameplay recordings using CNNs and boosted trees to identify aim errors and wallhack patterns without client software, featuring a WebGL-based 3D visualizer and ray-casting visibility checks (source: wiki/sources/descriptions/28errors__tick64.md)
- [[shywolf91-aos-demo-toolkit]] — shywolf91 Python toolkit for Ace of Spades 0.75/0.76 demos; scores aim in a window around each kill with XGuardian-derived features and line-of-sight checks, exports CSV, and renders first-person MP4 clips for staff—explicitly human-review evidence, not an automatic detector (source: wiki/sources/descriptions/shywolf91__aos-demo-toolkit.md)
- [[eigen-anticheat]] — voilecx Paper/Folia Scala 3 plugin; PacketEvents per-tick aim/movement feature rows with lag-compensated client-view reconstruction; combat vs baseline windows streamed to authenticated WebSocket ML backend for labelled datasets and inference (GrimAC/Shard-inspired transaction lag compensation) (source: wiki/sources/descriptions/voilecx__eigen.md)
- [[powerac]] — katze225 Paper/Folia Java plugin; embedded CNN over fixed-window rotation telemetry from packet listeners; in-game labeled-sample collection with asynchronous on-server retraining; staff logs, Discord webhooks, and plugin API/events—no remote inference or license server (source: wiki/sources/descriptions/katze225__PowerAC.md)
- [[vyx-anticheat]] — elijoewashacked-pixel Paper **1.20+** Spigot/Paper/Purpur plugin; Bukkit-event combat/movement/inventory/world checks plus lightweight statistical “mini AI” scoring of click rhythm, aim, and reaction against a server clean-player baseline with a strict CPU time budget—on-server heuristics, not remote ML (source: wiki/sources/descriptions/elijoewashacked-pixel__VyxAntiCheat.md)
- [[wepac]] — wepposs Paper/Spigot **1.21+** Java plugin; hybrid rule-based movement/combat/block/inventory checks plus embedded **MLP** cheat scoring with per-player adaptive thresholds; inline Netty packet inspection and movement physics simulation; online learning from punishments, staff labels, and filtered legit PvP; persisted weights across restarts (source: wiki/sources/descriptions/wepposs__WepAC.md)
- [[mkac]] — korpys667 Paper/Folia Kotlin/Java 21 open-source combat AC; packet checks plus **hosted MKAC API** ML scoring for killaura and aim-assist from input patterns; violation logging, YAML punishments, optional SQLite/MySQL/Redis cross-server alerts; in-game monitoring, suspicion review, and data-collection commands (source: wiki/sources/descriptions/korpys667__MKAC.md)
- [[foxac]] — korpys667 Paper/Folia Kotlin open-source combat AC; utilizes machine learning models via official hosted API to analyze player mouse movements to detect killaura and aim assist; packet checks + SQLite/MariaDB + WorldGuard + in-game HUD monitoring (source: wiki/sources/descriptions/korpys667__FoxAC.md)
- [[oculus-ai]] — gobgolaxi Paper/Folia Java plugin; ProtocolLib + hosted OculusAI API; neural **PvP aim** and **end-crystal** combat models plus wall/hitbox rule checks; per-player suspicion buffers with separate alert/punishment thresholds; staff live monitoring, in-game config, punishment replay URLs, and dataset/NPC test tooling (source: wiki/sources/descriptions/gobgolaxi__OculusAI.md)
- [[minecraft-anticheat-docs]] — aethelreborn structured Markdown primer on Minecraft server-side combat/reach analysis, heuristic and ML detection models, and latency compensation for Java Edition plugins (GrimAC/Vulcan/Matrix context; documentation-only Guide lane) (source: wiki/sources/descriptions/aethelreborn__minecraft-anticheat-docs.md)
- [[mlanticheat]] — Minecraft Paper 1.21.4+ combat AC; per-server ensemble neural + logistic models + anomaly detection over combat rotations; operator labeling, Shadow Mode review, optional PacketEvents rotation tracking, automatic retraining (gravemaulr)
- [[ml-anticheat]] — truly-tren hybrid ML (off-thread BehaviorConvGRU sequence classifier via ONNX Runtime / pure-Java fallback) and deterministic physics anti-cheat for PaperMC and Fabric Minecraft servers, combining specialized honeypots, heuristic mining trackers, and distance-gated Anti-ESP (source: wiki/sources/descriptions/truly-tren__ml-anticheat.md)
- [[hyperastro-osuvendetta]] — AI anti-cheat for osu! analyzing replay files with Bi-LSTM models. (source: wiki/sources/descriptions/hyperastro__osuVendetta.md)
- [[model-anti-cheat]] — DayZ server-side ML pipeline; mission-script per-second telemetry (position, view, weapon, raycast line-of-sight) + Python feature extraction + RandomForest aimbot/movement anomaly classifier (sample cheater sessions)
- [[cs2-anti-cheat-ml-research]] — essensha CS2-framed notebooks on **synthetic** match telemetry: temporal validation, calibrated logistic/Isolation Forest baselines, NetworkX co-play coordination graphs, concept drift and skill-segment fairness metrics, and human-review capacity simulations—offline pipeline research, not live AC (source: wiki/sources/descriptions/essensha__cs2-anti-cheat-ml-research.md)
- [[anticheat-with-xgboost]] — PanodManodee UE5 Lyra server-side research: decode UDP pcaps, align ground-truth cheat labels from server logs, export sliding-window network aggregates, train multi-label **XGBoost** for DoS/lag-switch/aimbot/wallhack/hit-redirection classes—protocol-level features without client instrumentation (source: wiki/sources/descriptions/PanodManodee__AntiCheat-with-XGBoost.md)
- [[anticheat-engine]] — bvishwesh unsupervised **Isolation Forest** over multiplayer session telemetry (velocity, accuracy, headshot rate, APS); **FastAPI** scoring, multi-session confidence, shadow-lobby quarantine, adaptive thresholds, SecOps HTML dashboard + simulator—end-to-end behavioral AC prototype without signature lists (source: wiki/sources/descriptions/bvishwesh__AntiCheat-Engine.md)
- [[deep-learning-anti-cheat-csgo]] — CS:GO deep-learning anti-cheat implementation (memory scan, code integrity, process/debugger checks, network packet validation; detection-to-response pipeline; gmh5225)
- [[ark]] — distributed-GPU deep learning framework for scaled offensive/defensive ML training (gmh5225; cheat / Tool)
- [[game-cheating-exploit-detection-agent-skill]] — Claude Code skill + Python engine; statistical/invariant aimbot, wallhack, macro, memory-tamper, and exploit detectors with evidence-chain verdicts and CI-tested harness (dungnotnull)
- [[inputseal]] — jawaadalah stdlib-only Python CLI; JSONL input-interval entropy/regularity/burst statistics → human-vs-script verdicts without trained models—offline timing triage for P2E, tournaments, and macro/bot loops (source: wiki/sources/descriptions/jawaadalah__inputseal.md)

## Related

[[hardware-input-injection]] · [[input-provenance]] · [[detector-operations]] · [[usb-monitor-bof]] · [[research-rigor]] · [[present-hook]] · [[kernel-mouse]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]
