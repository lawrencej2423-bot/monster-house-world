# Unity Hub Windows Installer — URL Hunt Findings

Checked: 2026-11-22 ~18:12 PST (curl HEAD + range GET, Windows Chrome UA)

## ✅ VERIFIED WORKING — use this one

**`https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe`**

- HTTP **200 OK**
- Content-Type: **application/x-msdos-program**
- Content-Length: **193,133,232 bytes** (~184 MB)
- Last-Modified: Fri, 06 Nov 2026 19:43:33 GMT
- Accept-Ranges: bytes
- First bytes verified by range request: **`MZ` header** — a real Windows PE executable, not an HTML page.
- This is Unity's official CDN (same host as the old URL). Unity simply renamed the
  rolling installer: the old name dropped the architecture, the new one is `-x64`.
  (Noted publicly in chrisyarbrough/UnityCommandLineLauncher issue #40: "swap the old
  link for the new x64 version.")
- This is a rolling alias — Unity overwrites it on each Hub release, so it always
  serves the current Hub. That is the right behaviour for the finisher workflow,
  which just needs *a* current Hub to install the pinned Editor 2022.3.30f1.

**Drop-in fix for the finisher workflow (NOT applied — hunt only, per instructions):**
in `.github/workflows/finisher.yml`, "Download Unity Hub" step, change the
`Invoke-WebRequest -Uri` from the dead `.../hub/prod/UnityHubSetup.exe` to the
x64 URL above. Nothing else in that step needs to change; the downloaded file is
still saved locally as `UnityHubSetup.exe` and installed with `/S`.

## ✅ Also verified working — version-pinned alternative

**`https://public-cdn.cloud.unity3d.com/hub/prod/3.19.4/UnityHubSetup-3.19.4-x64.exe`**

- HTTP **200 OK**, Content-Type: application/x-msdos-program
- Content-Length: **187,238,512 bytes**, Last-Modified: Tue, 07 Jul 2026
- First bytes: `MZ` header verified.
- Immutable versioned path (pattern confirmed by microsoft/winget-pkgs PR #399627,
  which pins the winget `Unity.UnityHub` manifest to exactly this URL).
- Use only if a reproducible, never-changing Hub version is ever preferred over
  the rolling x64 alias. For the finisher, the rolling x64 alias above is the
  recommended choice.

(Also live, not needed: `.../hub/prod/UnityHubSetup-arm64.exe` — 200,
application/x-msdos-program, 183,652,416 bytes, `MZ` header. GitHub's
windows-latest runners are x64, so this one is not applicable.)

## ❌ Dead ends — every other URL tried

| URL | Result |
|---|---|
| `https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe` (the URL currently in finisher.yml + FINISHER_RUNBOOK.md) | **404 Not Found**, Content-Type application/xml, Content-Length 1 (S3 error body) |
| `https://hub.unity3d.com/windows` | 301 → `https://unity.com/unity-hub` (HTML page, not a file) |
| `https://unity.com/unity-hub` | 308 → `/download`, then 307 into a Unity OAuth authorize flow — a web page journey, no direct file |
| `https://unity.com/download` | 307 → Unity OAuth authorize flow — no direct file; the page's installer link is rendered client-side and is the x64 CDN URL above |

## Bottom line

The finisher's Unity Hub step is blocked by exactly one string: the missing
`-x64` in the filename. Swap in
`https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe`
(verified 200, real executable, ~184 MB) and that step should pass.
No workflow files were edited and nothing was pushed in this hunt.
