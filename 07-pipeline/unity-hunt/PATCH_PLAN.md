# PATCH PLAN — Finisher workflow: Unity Hub install fix (READY TO APPLY, NOT APPLIED)

Status: **plan only.** No workflow file was edited, nothing committed or pushed.
Apply this the moment a working Unity Hub install method is confirmed.
Target file: `.github/workflows/finisher.yml` (in `repo/`)
Mirror copy to patch identically: `~/workspace/highrise-bot/world-building/finisher-prep/finisher.yml`
(same content, its download line is **104**, one less than the repo copy's 105 — all other
step line numbers shift by −1 there too. Patch both or the draft and the armed copy will drift.)

---

## 1. The failing step — exact location

Only **one executable line** downloads Unity Hub. Everything downstream of it
(the silent install, the headless Editor install) is blocked by its 404, not broken itself.

### 1a. The download step (THE failure point)

File: `.github/workflows/finisher.yml`, lines **102–105**:

```yaml
      - name: Download Unity Hub
        shell: pwsh
        run: |
          Invoke-WebRequest -Uri "https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe" -OutFile "$env:RUNNER_TEMP\UnityHubSetup.exe"
```

Line **105** is the only line that must change if a fixed direct URL is found.
Verified 2026-11-22 ~18:04 PST: that URL returns **HTTP 404 (AmazonS3)**.
`https://hub.unity3d.com/windows` 301-redirects to `https://unity.com/unity-hub`
(a download *page*, not an installer file) — do not substitute it as-is.

### 1b. The install step (depends on 1a, otherwise sound)

File: `.github/workflows/finisher.yml`, lines **107–112**:

```yaml
      - name: Install Unity Hub silently
        shell: pwsh
        run: |
          $p = Start-Process "$env:RUNNER_TEMP\UnityHubSetup.exe" -ArgumentList "/S" -Wait -PassThru
          if ($p.ExitCode -ne 0) { throw "Unity Hub install exit code $($p.ExitCode)" }
          if (-not (Test-Path "C:\Program Files\Unity Hub\Unity Hub.exe")) { throw "Unity Hub.exe not found after install" }
```

This step only changes if the replacement install method is **not** a
`UnityHubSetup.exe`-style NSIS installer (see Option B in §3).

### 1c. Stale claims that cite the dead URL as "VERIFIED" (update in the same patch)

- `.github/workflows/finisher.yml` lines **28–29** (header comment):
  ```
  #   VERIFIED  Unity Hub silent install: UnityHubSetup.exe /S, from
  #             https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe
  ```
- `12-finisher/FINISHER_RUNBOOK.md` lines **48–51** (§1, step 1):
  ```
  1. Download Unity Hub:
     `https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe`
     **[VERIFIED — this is Unity's official CDN URL, cited in Unity/VRChat
     deployment docs]**
  ```
  Both are now **false as written** (URL 404s). The patch must reword them to name the
  replacement URL/method and its verification date, or downgrade the tag — otherwise the
  next reader will re-trust a dead link.

---

## 2. Unity Editor version verdict

**Required version: Unity `2022.3.30f1` — consistent everywhere, NO discrepancy found.**

Evidence (repo-wide grep for version strings, 2026-11-22):

| Source | Line(s) | Says |
|---|---|---|
| `.github/workflows/finisher.yml` header | 11–12 | "pinned Unity Editor (2022.3.30f1)" |
| `.github/workflows/finisher.yml` dispatch input | 51–52 | `unity_changeset` = "Unity 2022.3.30f1 changeset hash…" |
| `.github/workflows/finisher.yml` Step 3 | 124, 128, 134–135, 138 | installs `--version 2022.3.30f1`; polls `C:\Program Files\Unity\Hub\Editor\2022.3.30f1\Editor\Unity.exe` |
| `.github/workflows/finisher.yml` summary | 228 | "Unity Hub + Unity 2022.3.30f1 installed" |
| `12-finisher/FINISHER_RUNBOOK.md` | 45–46, 59, 62–68 | "Highrise pins **Unity 2022.3.30f1** — do not substitute" [VERIFIED — Highrise Beginner Guide, Lecture 2] |
| `design-docs/STUDIO_SETUP.md` | 41, 55, 147, 187 | 2022.3.30f1 |
| `design-docs/FEASIBILITY.md` | 42, 53, 78, 85, 100, 110 | 2022.3.30f1 (Highrise Studio pin, Lecture 2) |
| `design-docs/FREE_CLOUD.md` | 3, 41, 58, 112 | 2022.3.30f1 |

Flags / caveats (not discrepancies):
- **No `ProjectVersion.txt` exists in the repo** (`find` for `ProjectVersion.txt` and
  `*.unity` returned nothing). That is expected, not a conflict: the repo deliberately
  holds no Unity project/scene — the Studio project is created by Highrise Studio Hub
  at finish time (runbook §3.3), and a real project's `ProjectVersion.txt` would then
  read `m_EditorVersion: 2022.3.30f1`. There is therefore no in-project version file to
  contradict the workflow; the pin rests entirely on the Highrise Lecture 2 citation.
- No other Unity version string appears anywhere in the repo (grep for other
  `20xx.x` patterns outside `2022.3` came back empty).
- The **changeset hash for 2022.3.30f1 is still unconfirmed** — it is a
  `workflow_dispatch` input (`unity_changeset`, finisher.yml lines 51–54, default `""`),
  not hard-coded. Runbook §1.3 / §8.3: confirm it from Unity's editor archive page for
  2022.3.30f1 at dispatch time, or omit it (newer Hubs accept `--version` alone).

---

## 3. The patch — one-spot swap, two options

### Recommended refactor first (do this regardless of which option wins)

Hoist the installer URL (and the Editor version) into **one `env:` block** at the top
of the job, so any future URL rot is a one-line fix and no step body ever changes again.

**Diff A — add the env block.** Insert after finisher.yml line **72**
(`    timeout-minutes: 120`), before the blank line / `steps:`:

```diff
     runs-on: windows-latest
     timeout-minutes: 120
+
+    env:
+      # ONE-SPOT SWAP POINT: if Unity's Hub installer URL rots again, change it
+      # here only -- the Download step below reads $env:UNITY_HUB_INSTALLER_URL.
+      UNITY_HUB_INSTALLER_URL: "__FILL_IN_WORKING_UNITY_HUB_URL__"
+      UNITY_VERSION: "2022.3.30f1"
 
     steps:
```

**Diff B — point the download step at the env var.** Replace line **105**:

```diff
       - name: Download Unity Hub
         shell: pwsh
         run: |
-          Invoke-WebRequest -Uri "https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe" -OutFile "$env:RUNNER_TEMP\UnityHubSetup.exe"
+          Invoke-WebRequest -Uri "$env:UNITY_HUB_INSTALLER_URL" -OutFile "$env:RUNNER_TEMP\UnityHubSetup.exe"
```

After Diff A + B, landing a fixed URL = editing **exactly one line** (the
`UNITY_HUB_INSTALLER_URL:` value in the env block), plus the stale-claim rewording in §1c.

Optional, same patch (removes the other hard-coded repeats of the version —
lines 128, 134, 135, 138 — so a future Highrise re-pin is also one spot):

```diff
-          $args = @("--", "--headless", "install", "--version", "2022.3.30f1")
+          $args = @("--", "--headless", "install", "--version", "$env:UNITY_VERSION")
...
-          while (-not (Test-Path "C:\Program Files\Unity\Hub\Editor\2022.3.30f1\Editor\Unity.exe")) {
-            if ((Get-Date) -gt $deadline) { throw "Timed out waiting for Unity 2022.3.30f1 install" }
+          while (-not (Test-Path "C:\Program Files\Unity\Hub\Editor\$env:UNITY_VERSION\Editor\Unity.exe")) {
+            if ((Get-Date) -gt $deadline) { throw "Timed out waiting for Unity $env:UNITY_VERSION install" }
...
-          Write-Host "Unity 2022.3.30f1 installed."
+          Write-Host "Unity $env:UNITY_VERSION installed."
```
(Step name on line 124 and the summary string on line 228 can stay literal —
they are labels, not logic.)

### Option A — a fixed direct URL lands

1. Apply Diff A with the real URL filled in, and Diff B.
2. **Nothing else changes.** Lines 107–112 (silent `/S` install + Hub.exe existence
   check) and all of Step 3 stay exactly as they are.
3. Reword the §1c claims to cite the new URL + verification date.

### Option B — an alternative install command lands (no direct .exe URL)

If the winning method is a package-manager / action / scripted install instead of a
downloadable `UnityHubSetup.exe`, replace **both** Step 2 steps (current lines
**102–112**, i.e. the whole "Download Unity Hub" + "Install Unity Hub silently" pair)
with a single step. Placeholder shape — fill in exactly one block:

```yaml
      - name: Install Unity Hub (__FILL_IN_METHOD_NAME__)
        shell: pwsh
        run: |
          # __FILL_IN_INSTALL_COMMAND__   e.g. winget / choco / setup action equivalent
          if (-not (Test-Path "C:\Program Files\Unity Hub\Unity Hub.exe")) { throw "Unity Hub.exe not found after install" }
```

Hard requirements for whichever command fills the placeholder, so Step 3 works untouched:
- It must be **silent/non-interactive** (runner has no human at a dialog).
- It must leave the Hub at the default path Step 3 hard-codes on line 127:
  `C:\Program Files\Unity Hub\Unity Hub.exe` — if the method installs elsewhere,
  line 127 (`$hub = "C:\Program Files\Unity Hub\Unity Hub.exe"`) is the one extra
  line that must change, and the existence check in the replacement step must
  point at the same new path.
- Keep the final `Test-Path … Unity Hub.exe` throw: it is the only proof the
  install landed before the 60-minute Editor-install poll starts.

### After either option

- Re-run the workflow via `workflow_dispatch`. Expected progression: Step 2 green →
  Step 3 polls up to 60 min for
  `C:\Program Files\Unity\Hub\Editor\2022.3.30f1\Editor\Unity.exe` → staging artifact
  uploads. (Dispatch with `unity_changeset` filled if the installed Hub rejects
  `--version` alone — runbook §8.3.)
- Do NOT trust the run Summary text as proof: it is a static template that prints
  "Unity Hub + Unity 2022.3.30f1 installed on the runner" even on failed runs
  (finisher.yml lines ~220–232, `if: always()`). Trust step results + the artifact.
- Known next wall after this patch, unchanged: the Unity **license** wall
  (runbook §1.4) — the Editor may refuse to open on a runner with no Unity
  account sign-in. This patch does not solve that and does not claim to.
