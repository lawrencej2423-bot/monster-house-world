# Monster House World — GitHub Build Route

Free workaround chosen by the user 2026-11-22: **no paywall, no credit card.**

## How it works
- The world project lives in a **public GitHub repository** (world files only — no personal info, no tokens).
- GitHub Actions standard runners for public repos are **free and unlimited**; the Windows runner is **4 CPU / 16 GB RAM**.
- A workflow on `windows-latest` installs **Unity 2022.3.30f1** (the version Highrise Studio supports) plus the Highrise Studio package, opens the project Jett authored as files, and builds it.
- Master copies of every world file stay with Jett AND in the repo — edits tomorrow = edit files, re-run the workflow. Nothing is lost when a runner finishes; runners are disposable by design.

## Known unproven steps (test in order)
1. **Probe run** — measure the runner's real free disk space and install Unity Hub + Editor 2022.3.30f1 headless. Unity's install is large; disk is the main risk.
2. **License** — running the Unity Editor in CI needs a Unity Personal license activation (free Unity ID account; GameCI-style license file kept as a repo secret, never in files).
3. **Highrise package** — get the Highrise Studio Unity package into the project without the Studio Hub GUI (Hub is only a manager; the package is the real tech).
4. **Publish** — Highrise's Upload normally happens via the editor's Upload button after in-editor Highrise sign-in. A scripted publish path is NOT yet verified; if it doesn't exist, the fallback is: CI builds/validates everything, and the one Upload click happens in a single interactive session later.

## Repo layout (planned)
- `project/` — the Unity/Highrise project files authored by Jett (Monster House front yard design: see ../DESIGN.md)
- `.github/workflows/probe.yml` — environment + Unity install test
- `.github/workflows/build.yml` — full build (added after probe passes)
