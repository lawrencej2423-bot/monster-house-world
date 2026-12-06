# Studio Hub Editor-Detection Fallback — Monster House EC2 Box

**Problem (on the box, 2026-11-23):** Highrise Studio Hub 0.5.2 refuses New Project —
"Currently installed: 2022.3.30f1 Required: 6000.0.67f1". Unity 6000.0.67f1 **is**
installed and Unity Hub sees it, but Studio Hub's Settings list only 2022.3.30f1 under
"Unity Editor Locations" plus "Missing Unity Editor Versions: ✗ 6000.0.67f1". Its own
"Update Now" install failed twice (timeout, then "Editor already installed in this
location"), and the Settings "Add More" picker does not retain a manually added path
to `C:\Program Files\Unity\Hub\Editor\6000.0.67f1\Editor\Unity.exe`.

**Researched:** 2026-11-23 (web + local docs only; the EC2 box was not touched).
Fixes are ordered most-likely first. Anything no source could confirm is labelled
**NOT PUBLISHED** rather than guessed.

---

## FIX 1 (most likely): Update Studio Hub past 0.5.2 — this symptom is a named, fixed bug

The "Add More" path not being retained is not a new mystery — it is the exact bug
Highrise fixed in **Studio Hub 0.5.4**. Official release notes (Highrise staff post,
Create Forum, "Studio Hub 0.5.2" thread, post #5, July 9, 2024):

> "## Studio Hub 0.5.4
> This release is important for all our creators encountering the **'Invalid License'** error. Updating to **version 0.5.4** will resolve this issue.
> - Resolved an issue with missing Unity licenses upon project opening (now requires Unity Hub for license activation).
> - **Fixed issues related to preserving and displaying paths in settings.**
> - Enhanced new project creation by saving the selected directory as the default."

Source: https://createforum.highrise.game/t/studio-hub-0-5-2/1469/5

Detection itself is also a historically patched area — Studio Hub 0.5.0's notes lead
with: "• **Enhanced detection for Unity Hub and Unity Editor** • Refined Settings user
interface for smoother navigation…"
Source: https://createforum.highrise.game/t/studio-hub-0-5-0/1142/1
(mirrored at https://highrise.game/es-CL/news/studio-hub-0-5-0-1142)

**Steps:**
1. Accept the Hub's own pending update (the box shows an update to **0.6.2** waiting;
   0.6.2 is *newer* than the 0.5.4 that already contains the paths fix, so the fix is
   expected to be in it — see §5 for what is and isn't published about 0.6.2). If the
   in-app updater fails, reinstall from the official download page instead:
   https://create.highrise.game/highrise-studio (the page Lecture 2 links to).
   Reinstalling the Hub does not touch Unity installs or the staged files.
2. After the update, open Studio Hub → Settings → Unity Editor Locations → **Add
   More** → select `C:\Program Files\Unity\Hub\Editor\6000.0.67f1\Editor\Unity.exe`.
3. **Verify the fix took:** fully quit Studio Hub, relaunch it, and confirm
   6000.0.67f1 is still listed and "Missing Unity Editor Versions" is clear *before*
   attempting New Project. Persistence across a restart is the whole point of the
   0.5.4 fix — a path that only shows until restart means the update didn't apply.
4. New Project → Basic Template → Create.

## FIX 2: Make Unity Hub itself register 6000.0.67f1 via "Locate" first

Studio Hub detects editors in cooperation with Unity Hub (0.5.0: "Enhanced detection
for Unity Hub and Unity Editor"). On this box, 6000.0.67f1 was installed by Unity's
**standalone installer**, not through Unity Hub (see local `EDITOR_INSTALL_ERROR.md`:
the Hub headless install failed with INSTALL_ERROR; the standalone installer
succeeded). An editor Unity Hub has never registered may be invisible to Studio
Hub's detection even though Unity Hub's version list can be made to show it.

Unity's own support doc for an editor that exists on disk but isn't properly linked:

> "Alternatively, if you already have the Editor version saved on your machine, click
> **Locate** and find the .exe using the file explorer. This links the Editor version
> to the Hub."

Source: https://support.unity.com/hc/en-us/articles/4402520309908-How-do-I-add-a-version-of-Unity-that-does-not-appear-in-the-Hub-installs-window

**Steps:**
1. Unity Hub → Installs → **Locate** → browse to
   `C:\Program Files\Unity\Hub\Editor\6000.0.67f1\Editor\Unity.exe` → Select Editor.
2. Confirm 6000.0.67f1 now appears in Unity Hub's Installs list as a located install.
3. Fully restart Studio Hub and re-check Settings → Unity Editor Locations.
4. If Studio Hub still doesn't pick it up, proceed to Fix 3 or Fix 4.

## FIX 3: Edit Studio Hub's settings file directly (the live session's current attempt)

**Exact file name and key: NOT PUBLISHED.** No official doc, forum post, GitHub repo,
or community page found in this research names Studio Hub's settings file, its
format, or the key that holds editor paths. Do not trust any specific filename/key
quoted from memory — identify the file empirically on the box:

**Discovery procedure (do with Studio Hub fully closed):**
1. Back up before touching anything: copy the candidate folder (step 2) to a
   `*.bak` sibling first.
2. Candidate roots, in order: `%APPDATA%\Highrise Studio Hub\`,
   `%APPDATA%\com.pz.studio\`, `%APPDATA%\Studio Hub\`, and the same three under
   `%LOCALAPPDATA%\`. (`com.pz.studio` is the app identifier visible in Highrise's
   official installer CDN path — `…/unity-builds/com.pz.studio.windows/127/
   StudioHubInstaller.exe`, resolved in local `STUDIO_HUB_URL.md` from
   https://createforum.highrise.game/t/studio-hub-0-5-2/1469 — but no source
   confirms it is also the AppData folder name.)
3. Inside the candidates, find the file that actually holds the locations: search
   the folder's text files for the string Studio Hub already displays —
   `2022.3.30f1` (or the old editor's path). The file and key containing that string
   are, by construction, the Unity Editor Locations store; the same file should
   show whether the format is JSON and how a path entry is shaped.
4. Add the 6000.0.67f1 entry **in exactly the same shape** as the existing
   2022.3.30f1 entry (same key, same string format — full path to `Unity.exe` if
   that's what the existing entry holds). Change nothing else.
5. Relaunch Studio Hub and verify as in Fix 1 step 3. If the entry vanishes on
   launch, the Hub is rewriting the file from another source (registry or a second
   config) — stop and go to Fix 1/Fix 4 rather than fighting the rewrite.

## FIX 4 (bypass): Skip Studio Hub's New Project gate — open a project folder in Unity directly

There is **no documented CLI, Unity Hub template, or headless route** for creating a
Highrise Studio project (searched: official docs, Create Forum, community repos —
see local `phone-routes/ROUTE_09_TEXT_AUTHORED_PROJECT.md`, which concluded the
official `hr` launcher "only work[s] while the project is open in Unity" and no
headless/CLI scene-building or project-creation mode is documented anywhere).

What *does* exist: **the Hub is only the manager; the project is a folder, and all
building/uploading happens inside Unity.** Highrise's own description:

> "Hub is a slim application that is there to help you manage everything outside of
> creating, such as installing the correct Unity version, creating and managing
> your projects… The Studio Package is what gives you all of the wonderful Highrise
> features. It's a Unity package that is added to the Unity Editor."

Source: https://createforum.highrise.game/t/highrise-studio-hub-package-0-2-2/862

And the official getting-started guide treats existing projects as first-class:
"In Studio Hub, click `New Project`… **Do you have an existing project? Learn how to
import it.**" — with all subsequent steps (sign in, build, upload) happening in the
Unity Editor.
Source: https://liveops-create.highrise.game/learn/studio/basics/getting-started

**Bypass steps:**
1. Obtain a valid Studio project folder **once**, by any of: (a) a template project
   created by a working Studio Hub anywhere and copied over; (b) a public community
   Studio project — real, complete world projects live on GitHub as plain files
   (e.g. https://github.com/nautisshadrick/studioprojects, documented in local
   `ROUTE_09…md` §2). Our own staged payload (18 Lua + 3 UXML + Placements.lua) is
   editor-agnostic and drops into such a project's `Assets/` the same way it drops
   into a Hub-created one.
2. Open that folder **directly in Unity 6000.0.67f1** (Unity Hub → Projects → Open,
   or launch `Unity.exe -projectPath <folder>`), never involving Studio Hub.
3. Confirm `Library/Highrise/hr` exists after first open (proves the Studio package
   is live), copy the staging `Assets/` in, and continue with the normal stage-2
   script (scene objects, templates, Play test, Upload — all inside Unity).
4. Caveat: this bypasses the **New Project gate only**. If Studio Hub is later
   needed for project-list management, Fix 1 is still the cure. First-ever template
   creation from nothing still requires a working Hub *somewhere* — route (b)
   exists precisely so that "somewhere" doesn't have to be this box.

---

## Answers to the specific research questions

**Q1 — Where/how does Studio Hub store Unity Editor Locations?**
**Not published in any source found.** No official doc, forum thread, GitHub issue,
or community post names the folder, file, format, or key. The only hard facts
sourced: the settings exist and are user-editable via Settings → Unity Editor
Locations (the UI the box already shows), and 0.5.4 fixed a bug in "preserving and
displaying paths in settings" (quote in Fix 1). Use Fix 3's discovery procedure to
identify the file on the box by searching for the known `2022.3.30f1` string.

**Q2 — Studio Hub 0.6.2 changelog?**
**No public changelog found.** The newest Hub release notes publicly indexed
anywhere (Create Forum "Studio Updates", Highrise news) are **0.5.4** (July 9, 2024,
quoted in Fix 1); the forum's Hub announcements stop at 0.5.x even though the Hub
itself has clearly moved on (it now requires Unity 6000.0.67f1, a Unity 6 version
the published beginner guide — still saying "Highrise Studio currently supports
Unity 2022.3.30f1", https://create.highrise.game/learn/studio/create/beginner-guide/lecture-two
— has not caught up with). The "0.6.2" number comes from the in-app updater on the
box, not from any public page. Whether 0.6.2 specifically changes editor detection
is **undocumented**; the detection/paths fixes *are* documented for 0.5.0/0.5.4, and
0.6.2 postdates both.

**Q3 — Known bug reports matching this failure?**
No forum bug report matching "Missing Unity Editor Versions" or "Studio Hub does
not detect installed Unity editor" was found (Create Forum search returned only
release posts). The symptom is, however, officially acknowledged *as a class* by
the two release-note lines quoted above: 0.5.0's "Enhanced detection for Unity Hub
and Unity Editor" and 0.5.4's "Fixed issues related to preserving and displaying
paths in settings." Our failure mode — a manually added path not being preserved
in settings on 0.5.2 — matches the 0.5.4 fix description word for word. No other
confirmed fix (registry edit, config key, reinstall order) is published anywhere
found.

**Q4 — Any route around the New Project gate?**
No CLI, no Unity Hub template, no headless mode — none exists in any source found.
The one real bypass is Fix 4: a Studio project is a folder; open an existing one
directly in Unity and do everything (including Upload) inside the Editor. Studio
Hub is required only to *create a template project from nothing*, and that one
act can happen on any working machine or be sourced from a public project repo.

## Sources
- Studio Hub 0.5.4 notes (paths-in-settings fix): https://createforum.highrise.game/t/studio-hub-0-5-2/1469/5
- Studio Hub 0.5.2 notes: https://createforum.highrise.game/t/studio-hub-0-5-2/1469
- Studio Hub 0.5.0 notes (enhanced editor detection): https://createforum.highrise.game/t/studio-hub-0-5-0/1142/1
- Hub/Package architecture (Hub = manager, Package = the features): https://createforum.highrise.game/t/highrise-studio-hub-package-0-2-2/862
- Getting started (New Project vs. existing project; work happens in Unity): https://liveops-create.highrise.game/learn/studio/basics/getting-started
- Beginner Guide Lecture 2 (still pins Unity 2022.3.30f1 — stale vs. the live Hub): https://create.highrise.game/learn/studio/create/beginner-guide/lecture-two
- Unity Support, "Locate" links an on-disk editor to Unity Hub: https://support.unity.com/hc/en-us/articles/4402520309908-How-do-I-add-a-version-of-Unity-that-does-not-appear-in-the-Hub-installs-window
- Local: `ec2-setup/STUDIO_HUB_URL.md` (official installer CDN path / app id), `ec2-setup/EDITOR_INSTALL_ERROR.md` (6000.0.67f1 came from the standalone installer), `phone-routes/ROUTE_09_TEXT_AUTHORED_PROJECT.md` (no headless route; projects are files; community project repos)
