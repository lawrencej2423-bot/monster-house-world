# Unity Editor Install Failure — INSTALL_ERROR (Hub headless, as SYSTEM via SSM)

Researched 2026-11-22. Context: Unity Hub installed fine on the Windows
Server 2022 EC2 box, but `Unity Hub -- --headless install --version
2022.3.30f1 --changeset 70558241b701`, run as **SYSTEM** through AWS SSM
Run Command, downloaded the editor to ~99%, validated it, then failed
during the install phase with:

```
Installation Failed: Error happened while executing the installer. Aborting. (INSTALL_ERROR)
```

Legend: **[VERIFIED]** = stated in a cited source. **[UNVERIFIED]** =
plausible / community practice, not confirmed in an official source.

---

## 1. What the error means

- INSTALL_ERROR is the Hub's generic wrapper for "the Editor installer
  process itself failed" — the download and validation phases had already
  succeeded, so this is **not** a network/download problem. Unity Support
  makes the same point about its generic install errors: the specific
  cause lives in the Hub logs, not in the error string. **[VERIFIED]**
  (https://support.unity.com/hc/en-us/articles/28179325110548-Why-can-t-I-download-the-Unity-Editor)
- Hub logs on Windows are at `%UserProfile%\AppData\Roaming\UnityHub\logs`.
  **[VERIFIED]** (https://docs.unity.cn/hub/manual/Help.html)
  Under SYSTEM that profile is
  `C:\Windows\System32\config\systemprofile\...` — i.e. the Hub ran with
  the system profile's AppData/temp, not a real user's. **[UNVERIFIED —
  path is standard Windows behavior, not Unity-documented]**
- The Hub CLI itself is officially still **Preview (experimental)**.
  **[VERIFIED]** (https://docs.unity.cn/hub/manual/HubCLI.html)
  As of Hub 3.7.0-beta.1, some CLI errors are hidden unless you pass the
  `--errors` flag. **[VERIFIED]** (same source)

## 2. Known / likely causes in the SYSTEM-via-SSM context

1. **No interactive user session (most likely).** The Hub is an
   Electron desktop app built around an interactive, signed-in user
   session; its documented deployment story (SCCM etc.) covers silently
   installing the *Hub itself* (`UnityHubSetup.exe /S`, local admin
   required) — it does **not** document headless Editor installs running
   as SYSTEM in session 0. **[VERIFIED that the docs cover only the Hub
   installer]** (https://docs.unity.cn/2018.2/Documentation/Manual/GettingStartedHubAdvancedConsiderations.html)
   That the Editor's installer child process then dies when spawned from
   a non-interactive SYSTEM context is the best fit for "downloaded and
   validated fine, died while executing the installer" — but Unity does
   not say this in so many words. **[UNVERIFIED as the stated cause]**
2. **SYSTEM profile / temp locations.** Hub downloads, extraction and
   logs all resolve under the running account's profile. Under SYSTEM
   that is the systemprofile folder, whose temp/AppData behavior differs
   from a normal user and is a known failure pattern for Electron/NSIS
   child installers. **[UNVERIFIED — no Unity source names this]**
3. **Bundled Visual C++ prerequisite failing.** The Editor installer
   installs a Microsoft Visual C++ 2010 runtime for the Progressive CPU
   Lightmapper; Unity's own command-line docs expose
   `-CPULightmapper=no` specifically to skip installing that component.
   A failing bundled VC++ step aborts the install. **[VERIFIED that the
   component and the skip flag exist]**
   (https://docs.unity.com/en-us/engine/6000.6/manual/get-started/install-and-upgrade/getting-started-installing-unity/installing-unity)
   Whether it is what failed here is **[UNVERIFIED]** — nothing in the
   Hub error string says so.
4. **Mandatory ASLR / exploit protection.** Unity's Hub FAQ: "You will
   need to add a system override for Mandatory ASLR because the Unity
   installer won't work with this setting enabled." Windows Server ships
   with stricter exploit-protection defaults than desktop Windows.
   **[VERIFIED as a documented Unity installer incompatibility]**
   (https://docs.unity.cn/hub/manual/Help.html) — applicability to this
   exact failure is **[UNVERIFIED]**.
5. **Generic machine factors Unity Support lists** for Hub install
   failures: permissions on the install location, security software
   blocking execution, broken/empty `PATH`, non-Latin install path,
   installing to a non-local drive. **[VERIFIED as Unity's list]**
   (https://support.unity.com/hc/en-us/articles/28179325110548-Why-can-t-I-download-the-Unity-Editor)
   Mostly ruled out here (local C: drive, plain path, SYSTEM has full
   rights) — listed for completeness.
6. **License caveat for Hub CLI generally:** "Unity Hub CLI commands do
   not work correctly if a license is not already active on the machine"
   (Codemagic's Unity CI docs). **[VERIFIED as stated there]**
   (https://docs.codemagic.io/knowledge-others/install-unity-version/)
   This bites project-open/build steps more than installs, but it is one
   more reason the Hub route is fragile on a never-signed-in box.

**Bottom line on cause:** the evidence points at the *execution context*
— an interactive-session desktop app spawning a child installer from a
non-interactive SYSTEM/SSM session (with the systemprofile temp/AppData
and a possible VC++-prerequisite or ASLR contribution) — not at the
download, the version, or the changeset. The download reaching ~99% and
validating is what rules the network out.

## 3. The documented standalone-installer route (recommended)

Unity's own automation documentation bypasses the Hub entirely:

- Unity Support's automated-build article gives the official component
  URL pattern **[VERIFIED]**:
  `http://download.unity3d.com/download_unity/{Changeset}/Windows64EditorInstaller/UnitySetup64.exe`
  (https://support.unity.com/hc/en-us/articles/211013503-How-can-I-have-a-fully-automated-build-process-that-can-fetch-and-install-any-version-of-Unity-into-our-build-environment)
- For this build (changeset `70558241b701`):
  - Pattern form: `https://download.unity3d.com/download_unity/70558241b701/Windows64EditorInstaller/UnitySetup64.exe`
  - Versioned-name form (the one in our runbook):
    `https://download.unity3d.com/download_unity/70558241b701/Windows64EditorInstaller/UnitySetup64-2022.3.30f1.exe`
  - **Probe result:** fetching the versioned-name URL returned
    **HTTP 200 with an empty body** — exactly what a text fetcher does
    with a large binary .exe, and not the 403/404 XML Unity's CDN
    returns for missing objects. So the versioned URL **appears to
    resolve**. **[PARTIALLY VERIFIED]** — confirm on the box with a
    HEAD/range request (or just watch the downloaded file size,
    ~3–4 GB) before running it; if the versioned name 404s there, use
    the pattern form `UnitySetup64.exe`, which is the filename Unity
    Support documents.
- Silent flags **[VERIFIED]** (Unity Manual, "Install Unity from the
  command line"):
  - `/S` — silent install, no user interaction.
  - `/D=PATH` — install root; must be the **last** argument, **no
    quotes** even if the path has spaces. Default 64-bit root:
    `C:\Program Files\Unity`.
  - The Editor executable lands at `<root>\Editor\Unity.exe`.
  - `-CPULightmapper=no` — skips the VC++ 2010 runtime component
    (see cause 3 above).
  (https://docs.unity.com/en-us/engine/6000.6/manual/get-started/install-and-upgrade/getting-started-installing-unity/installing-unity
  and https://docs.Unity3d.com/2019.1/Documentation/Manual/InstallingUnity.html)
- **Hub-layout tip [UNVERIFIED, follows from the two verified facts
  above]:** to land the editor where the Hub expects it, install with
  `/D=C:\Program Files\Unity\Hub\Editor\2022.3.30f1` — Unity.exe then
  sits at `...\2022.3.30f1\Editor\Unity.exe`, the standard Hub layout,
  and the Hub can also just use **Installs → Locate** to adopt it
  (Locate flow **[VERIFIED]**:
  https://support.unity.com/hc/en-us/articles/360058232571-Error-launching-the-editor-The-application-path-does-not-exist).
- The standalone NSIS installer is a plain executable with no
  session/profile dependencies of its own — this is the route Unity
  documents for automated deployment, and it is expected to run fine as
  SYSTEM under SSM. **[VERIFIED that it is the documented automation
  route; the SYSTEM outcome itself is UNVERIFIED until we run it]**

## 4. Making the Hub headless route work as SYSTEM

No official fix is documented. **[VERIFIED absence — Unity's deployment
docs cover the Hub installer only; the CLI is Preview]** Options, in
order of evidence:

1. **Run the Hub CLI inside an interactive Administrator session**
   instead of SSM/SYSTEM (e.g. the Fleet Manager desktop session):
   sign into the Hub once (also activates the free Personal license,
   addressing cause 6), then run the same headless install command from
   that session, adding `--errors` to surface hidden errors.
   **[UNVERIFIED as a fix — but it removes every SYSTEM-context factor
   at once]**
2. **Diagnose from the Hub log** at
   `%UserProfile%\AppData\Roaming\UnityHub\logs` (under SYSTEM:
   the systemprofile copy) — Unity Support's stated first step for all
   generic install errors. **[VERIFIED]**
3. **Pre-install the Visual C++ redistributables** (latest v14 x64, and
   2010 if not skipping it) before retrying, and/or add the
   **Mandatory ASLR program override** for the Unity installer per the
   Hub FAQ. **[VERIFIED that both are documented Unity/Microsoft
   remedies for installer failures generally; UNVERIFIED for this one]**

## 5. Recommended retry order

1. **Standalone installer via SSM (same SYSTEM channel that failed for
   the Hub):** download the versioned URL above (fall back to
   `UnitySetup64.exe` if it 404s), run
   `UnitySetup64-2022.3.30f1.exe /S /D=C:\Program Files\Unity\Hub\Editor\2022.3.30f1`
   (add `-CPULightmapper=no` if the first attempt fails the same way),
   then verify `Editor\Unity.exe` exists.
2. **If standalone also fails as SYSTEM:** read the installer/Hub logs,
   pre-install VC++ v14 x64 redistributable, check disk space and the
   Mandatory ASLR override, retry once.
3. **Hub headless retry only inside the interactive desktop session**
   (Fleet Manager), signed into the Hub, with `--errors` — not via SSM
   again; repeating the identical SYSTEM attempt has no new information
   going for it.
