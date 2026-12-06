# ALT_INSTALL — Installing Unity Hub + Unity Editor 2022.3.30f1 on a GitHub Actions Windows runner WITHOUT the dead UnityHubSetup.exe URL

Researched 2026-11-22 for the finisher workflow of
`lawrencej2423-bot/monster-house-world` (`.github/workflows/finisher.yml`).

**The problem:** finisher.yml Step 2 downloads
`https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe`.
Re-checked today with curl: **HTTP 404 (AmazonS3)**. Everything after it
(Step 3 editor install, staging) never runs.

**Fit with the existing workflow:** finisher.yml's Step 3 (Hub headless
editor install + poll for
`C:\Program Files\Unity\Hub\Editor\2022.3.30f1\Editor\Unity.exe`) is sound
and does not need to change for options 1 and 4 below — only Step 2's
download/install of the Hub is broken. Options 2 and 3 replace Step 3 too.

## Bonus verified fact — the missing changeset is now known

Unity's official release API
(`https://services.api.unity.com/unity/editor/release/v1/releases?version=2022.3.30f1&stream=LTS`,
queried 2026-11-22) gives exactly one result for 2022.3.30f1
(released 2024-05-21). Its Windows editor download path contains the
changeset:

> **2022.3.30f1 changeset = `70558241b701`**

This fills finisher.yml's currently-empty `unity_changeset` dispatch
input and unlocks options 2 and 3. Also from the same API response:
editor installer download size 3,332,148,224 bytes (~3.3 GB), installed
size ~6.2 GB — plan runner disk/time accordingly (same cost for every
option; the editor bits have to come down somehow).

---

## Ranked options

### 1. winget — `Unity.UnityHub` (RECOMMENDED: smallest change, official installer)

winget is Microsoft's package manager; the package is in Microsoft's
official `microsoft/winget-pkgs` repo and its manifest points at Unity's
own CDN installer (a *versioned* path — see note below), with the
publisher's SHA256. Verified 2026-11-22 via multiple sources, including
winget-pkgs PR #399627 which is specifically about the `Unity.UnityHub`
manifest's InstallerUrl.

Replace finisher.yml's "Download Unity Hub" + "Install Unity Hub
silently" steps with:

```yaml
- name: Install Unity Hub via winget
  shell: pwsh
  run: |
    winget install --id Unity.UnityHub --exact --silent `
      --accept-package-agreements --accept-source-agreements
    if (-not (Test-Path "C:\Program Files\Unity Hub\Unity Hub.exe")) { throw "Unity Hub.exe not found after winget install" }
```

Step 3 of finisher.yml then runs **unchanged** (Hub headless install of
2022.3.30f1; pass `unity_changeset: 70558241b701` on dispatch, or rely on
`--version` alone with a current Hub).

- **Official/maintained:** package manifest lives in Microsoft's winget
  repo (bot-updated per Hub release); the installer itself is Unity's.
  Community-submitted manifests, Microsoft-validated.
- **Version pinning:** Hub itself can be pinned (`--version <hubVer>`)
  but doesn't need to be — any current Hub installs 2022.3.30f1. The
  *editor* version stays pinned by Step 3.
- **Catches:**
  - winget must exist on the runner image. Current `windows-latest`
    images ship it; if a future image drops it, this step fails fast and
    option 3 is the fallback.
  - Same license wall as before: installing Hub + Editor does **not**
    activate a Unity license. Opening a project on the runner still
    needs a signed-in Unity account adding a free Personal license —
    unchanged from FINISHER_RUNBOOK §1.4, and still out of scope for CI
    in this project (no credentials in Actions).
  - Note: winget works because Unity's CDN *versioned* Hub paths are
    alive — e.g. `…/hub/prod/3.19.4/UnityHubSetup-3.19.4-x64.exe` and the
    rolling alias `…/hub/prod/UnityHubSetup-x64.exe` both returned
    **HTTP 200** today. Only the exact bare `UnityHubSetup.exe` name the
    workflow uses is 404. (If winget ever breaks, swapping the workflow's
    URL to the `-x64` alias is a one-line emergency fix — but winget is
    the durable route since its manifest is kept current by the bot.)

### 2. Unity CLI 1.0 — Unity's new official headless installer (best long-term, newest)

Unity shipped an official standalone CLI (`unity`) — 1.0 released
November 2026, explicitly built for CI/CD ("installing Editors, running
tests, producing builds, and managing licenses" — Unity blog,
docs.unity.com/en-us/unity-cli). It replaces the Hub for headless work;
it can also install the Hub itself (`unity hub install`).

```yaml
- name: Install Unity CLI + Editor 2022.3.30f1 (official Unity CLI)
  shell: pwsh
  run: |
    winget install --id Unity.CLI --exact --silent `
      --accept-package-agreements --accept-source-agreements
    # Archived versions are NOT in the CLI's promoted release list, so
    # the changeset is required for 2022.3.x (verified in Unity CLI docs):
    unity install 2022.3.30f1 -c 70558241b701 --accept-eula --yes
    unity editors -i   # confirm it landed
    # Optional, only if the Hub GUI is also wanted on the runner:
    # unity hub install
```

- **Official/maintained:** Unity itself; docs at docs.unity.com/unity-cli;
  install line `winget install Unity.CLI` is from Unity's own CI/CD blog
  post. (The winget id is `Unity.CLI` — no `.UnityHub`-style suffix.)
- **Version pinning:** exact — version + changeset are both explicit.
- **Catches:**
  - Very new (1.0, Nov 2026). Surface is documented as stable across 1.x,
    but this project would be an early adopter; the Hub-CLI pattern in
    finisher.yml Step 3 has a longer track record (VRChat VCC etc.).
  - Editor install path differs from the Hub layout — finisher.yml's
    poll path (`C:\Program Files\Unity\Hub\Editor\…`) must be replaced
    with `unity editors -i` / `unity editors path 2022.3.30f1` checks, or
    `unity install-path` set explicitly.
  - License: the CLI has `unity auth login` (interactive) and
    `unity license activate --personal` flows, but CI activation still
    needs the owner's Unity account — same wall as option 1, not solved
    here, and per project rules no Unity credentials go into Actions
    secrets. Installing the editor does not require opening it.
  - Driving an *open* 2022.3 editor via CLI Pipeline needs Unity 6+ —
    irrelevant here (finisher only installs + assembles files), but
    don't plan on CLI-driven Play/Upload for this 2022.3 project.

### 3. Direct Editor installer from Unity's download archive (no Hub at all for the editor)

Unity's release API (above) gives the canonical archive URL, verified
live today:

```
https://download.unity3d.com/download_unity/70558241b701/Windows64EditorInstaller/UnitySetup64-2022.3.30f1.exe
→ HTTP 200, Content-Length 3,332,148,864 (curl HEAD, 2026-11-22)
```

The Editor installer supports silent install per Unity's own 2022.3
manual ("Installing Unity from the command line": `/S` silent,
`/D=PATH` install dir). Point `/D` at the Hub layout and finisher.yml's
existing poll path works verbatim:

```yaml
- name: Install Unity 2022.3.30f1 directly (no Hub)
  shell: pwsh
  run: |
    $url = "https://download.unity3d.com/download_unity/70558241b701/Windows64EditorInstaller/UnitySetup64-2022.3.30f1.exe"
    Invoke-WebRequest -Uri $url -OutFile "$env:RUNNER_TEMP\UnitySetup64.exe"
    $p = Start-Process "$env:RUNNER_TEMP\UnitySetup64.exe" -ArgumentList "/S", "/D=C:\Program Files\Unity\Hub\Editor\2022.3.30f1" -Wait -PassThru
    if (-not (Test-Path "C:\Program Files\Unity\Hub\Editor\2022.3.30f1\Editor\Unity.exe")) { throw "Unity.exe not found after direct install" }
```

Add option 1's winget step alongside it **only if** the Hub itself is
wanted on the runner (the finisher's automated part doesn't use the Hub
GUI for anything else).

- **Official/maintained:** Unity's own archive + documented silent
  flags. The URL is immutable (changeset-addressed) — it cannot rot the
  way the rolling Hub alias did.
- **Version pinning:** perfect — the URL *is* the exact build.
- **Catches:**
  - No Hub: nothing manages modules/components. Extra modules (build
    supports etc.) are separate archive installers with their own URLs
    from the same release API response. The finisher needs no modules
    today (staging assembly only).
  - `/D` must be the **last** argument and the path must not be quoted
    (NSIS rule) — the snippet above follows that; if the path check
    fails, fall back to the default install dir
    (`C:\Program Files\Unity 2022.3.30f1\…` per the manual) and adjust
    the poll path.
  - License wall unchanged (install ≠ activation).

### 4. Chocolatey — `unity-hub` package (works, community-maintained, latest-only)

Package verified on community.chocolatey.org: id **`unity-hub`**
("Unity Hub (Install)"), version 3.21.3 at last crawl (Sep 2026; mirrors
track 3.22.x). Chocolatey is preinstalled on GitHub's Windows runner
images.

```yaml
- name: Install Unity Hub via Chocolatey
  shell: pwsh
  run: |
    choco install unity-hub -y --no-progress
    if (-not (Test-Path "C:\Program Files\Unity Hub\Unity Hub.exe")) { throw "Unity Hub.exe not found after choco install" }
```

Then finisher.yml Step 3 unchanged.

- **Official/maintained:** **community** package (single volunteer
  maintainer), not Unity. The package notes state plainly that Unity
  won't let the maintainer redistribute old Hub installers, so the
  package only ever installs the **latest** Hub.
- **Version pinning:** Hub can't be pinned (acceptable — see option 1);
  editor pinning still happens in Step 3.
- **Catches:** community-repo availability/moderation lag is an extra
  failure surface winget doesn't have; license wall unchanged. Ranked
  below winget for the same job with a weaker maintenance story.

### 5. `kuler90/setup-unity` GitHub Action (one-step, community, opaque)

A community action that downloads/installs Unity via the Hub and
auto-parses the changeset from Unity's site if not given:

```yaml
- name: Setup Unity 2022.3.30f1
  uses: kuler90/setup-unity@v1
  with:
    unity-version: 2022.3.30f1
    # unity-version-changeset: 70558241b701   # optional; auto-parsed if omitted
```

Outputs `unity-path` / sets `UNITY_PATH`.

- **Official/maintained:** community (kuler90 fork of davidmfinol's
  setup-unity), `@v1` line is old; no recent release cadence verified.
- **Catches:** it's a black box around the same Hub download problem —
  if its internal Hub URL is the dead one, it fails the same way and you
  can't fix it from the workflow. It also installs to its own path
  layout, so finisher.yml's poll path must be rewritten around its
  `unity-path` output. License activation is a *separate* companion
  action (`kuler90/activate-unity`) that wants Unity credentials as
  secrets — against this project's no-credentials-in-CI rule. Use only
  if options 1–4 all fail.

### 6. GameCI (`game-ci/unity-builder` etc.) — NOT recommended for this finisher

GameCI is the best-known Unity CI system, but it is a **build/test**
system, not an installer for a staging workflow:

```yaml
# Shape only — do not adopt for the finisher:
- uses: game-ci/unity-builder@v4
  env:
    UNITY_LICENSE: ${{ secrets.UNITY_LICENSE }}   # or UNITY_EMAIL / UNITY_PASSWORD / UNITY_SERIAL
  with:
    unityVersion: 2022.3.30f1
    targetPlatform: StandaloneWindows64
```

- **Why it doesn't fit:** (a) every GameCI path requires license
  credentials/license file in Actions secrets — this project's standing
  rule is no credentials in CI, and Personal licenses need a one-time
  manual activation to produce the license file; (b) on Windows, GameCI
  documents that licenses are not valid between container runs and must
  be acquired and returned every run; (c) the finisher doesn't build a
  player at all — it installs the editor and assembles files, so
  GameCI's machinery buys nothing and its Docker/Windows-container
  weight costs runner time. Revisit only if the project later wants
  real headless *builds* and the owner accepts the license-secret
  trade-off.

---

## Bottom line for finisher.yml

- **Do option 1 now:** swap Step 2's two steps for the single winget
  step; dispatch with `unity_changeset: 70558241b701`. Everything else
  in the workflow is untouched.
- **Option 3 is the strongest fallback** (immutable URL, verified live,
  no Hub dependency) and option 2 is where Unity is officially heading
  for CI — worth a trial run once option 1 is green.
- No option removes the known license wall for *opening* the project on
  the runner (FINISHER_RUNBOOK §1.4/§8.2) — all six only change how the
  Hub/Editor bits arrive. The automated finisher (convert → install →
  assemble → artifact) needs no license; the manual Studio/Play/Upload
  steps are unaffected.

## Sources (all fetched/verified 2026-11-22)

- Unity release API — 2022.3.30f1 record + Windows installer URL +
  changeset `70558241b701`:
  `https://services.api.unity.com/unity/editor/release/v1/releases?version=2022.3.30f1&stream=LTS`
- curl HEAD checks: dead `…/hub/prod/UnityHubSetup.exe` → 404;
  `…/hub/prod/UnityHubSetup-x64.exe` → 200;
  `…/hub/prod/3.19.4/UnityHubSetup-3.19.4-x64.exe` → 200;
  editor archive URL above → 200, 3,332,148,864 bytes.
- winget `Unity.UnityHub`: microsoft/winget-pkgs PR #399627 (manifest
  InstallerUrl pinning); winstall.app/apps/Unity.UnityHub
  (`winget install -e --id Unity.UnityHub`).
- Unity CLI: unity.com blog "CICD Made Easier with Unity CLI"
  (`winget install Unity.CLI`; `unity install <version> -m … --accept-eula --yes`);
  docs.unity.com/en-us/unity-cli reference (`-c/--changeset` required
  when the version isn't in the release list; `hub install` command).
- Unity 2022.3 manual, "Install Unity using installer files" +
  "Installing Unity from the command line" (`/S`, `/D=PATH`;
  UnitySetup64.exe example): docs.unity3d.com/2022.3.
- Chocolatey: community.chocolatey.org/packages/unity-hub
  ("Unity Hub (Install)", package id `unity-hub`, latest-only note).
- kuler90/setup-unity README (inputs `unity-version`,
  `unity-version-changeset` auto-parsed; outputs `unity-path`).
- GameCI docs: game.ci/docs/github/builder (license env secrets,
  Personal = license-file secret) and game.ci/docs/docker/windows-docker-images
  (Windows license per-run acquire/return limitation).
