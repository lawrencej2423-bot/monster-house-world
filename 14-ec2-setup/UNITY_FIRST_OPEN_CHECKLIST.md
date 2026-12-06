# Unity Hub First Open — Click-Ready Checklist

Situation: fresh Windows install of Unity Hub + Unity Editor. NOTE (2026-11-23): the live
Studio Hub requires Unity Editor 6000.0.67f1 — that is the editor that matters now;
2022.3.30f1 is also installed but superseded. Sign in with the existing
Unity ID (lawrence.j2423@gmail.com). Do the sections in order.

## 1. First launch and sign-in

Source: Unity Hub manual, "Install the Unity Hub" (docs.unity.cn/hub mirror of the
official Hub manual); Unity Hub toolbar reference (docs.unity.com/en-us/hub/toolbar-reference);
Unity Learn, "Getting Started with Unity," Lesson 1.1.

1. Open Unity Hub.
2. On the welcome page, choose the sign-in option to continue (first launch requires signing in with a Unity ID before you can navigate the app).
3. If Windows asks to let Unity Hub access file locations or connect through the firewall, allow it — the Hub manual says to accept these prompts so Hub can reach your projects, Editor installs, and cloud resources.
4. Click the account (profile) icon in the top right of the Hub window.
5. Click **Sign in**.
6. Enter the Unity ID email (lawrence.j2423@gmail.com) and password, and complete the sign-in. The owner types his own password himself — nobody else enters it, and it is never recorded.
7. Confirm you are signed in: your account initials now appear in the top right of the Hub (per Unity Learn).

## 2. Unity Personal license — the normal path is automatic

Source: "Managing licenses • Unity Hub" (docs.unity.com/en-us/hub/manage-license);
Unity Support, "How do I activate my license?" (support.unity.com).

Key facts from Unity: Unity Personal has **no serial number** and no offline/manual
activation. Signing into the Hub activates it automatically through named user
licensing. Signing out of the Hub returns the license.

8. After sign-in, do nothing else — the Personal license activates automatically.
9. To verify, click the **Settings** icon in the Hub.
10. Click **Licenses**.
11. Check that a Unity Personal license is listed as active (this view shows license type and activation date).
12. If the list looks stale, click **Refresh** in the Licenses view to pull your current licenses.

## 3. Only if no Personal license appears — get the free license manually

Source: "Managing licenses • Unity Hub" (docs.unity.com/en-us/hub/manage-license).

13. Click the **Settings** icon.
14. Click **Licenses** > **Add license**.
15. Click **Get a free personal license**.
16. Read the terms.
17. Click **Agree and get personal edition license**. (This click is the agreement step — there is no separate EULA screen documented for Personal.)
18. Go back to **Licenses** and confirm the Personal license is now listed.

Note (Unity Support): Unity Personal is only for users whose organization brings in
under $200K USD per 12 months and who don't already use Unity Pro, Enterprise, or
Industry.

## 4. Add the existing project folder to the Hub

Source: "Manage projects • Unity Hub" (docs.unity.com/en-us/hub/project-manage).

19. In the Hub, open the **Projects** window.
20. Click the **Add** dropdown in the top right of the Projects window.
21. Click **Add project from disk**.
22. In the file browser, navigate to the folder that contains the project (the folder holding the project's Assets / Packages / ProjectSettings).
23. Select that folder.
24. Confirm the project now appears in the Projects list.

## 5. Open the project — and handle a version warning if one appears

Source: "Manage projects • Unity Hub" (docs.unity.com/en-us/hub/project-manage);
Unity Learn, "Open the Unity Essentials project" (Editor version warning, **Open with [version number]**).

25. In the **Projects** list, click the project. It opens in the Unity Editor.
26. Expect the first open to take longer than usual — the Editor imports all assets on first open. Let it finish.
27. If the project's saved Editor version is not installed, the Hub opens a window instead: click **Install other Editor version** to download and install the matching one. For this project the matching version is 6000.0.67f1 — the runbook pins it (§1: do not substitute another version), so do not open the project with a different installed version. (Pin changed 2026-11-23: the live Studio Hub requires Unity 6000.0.67f1; the old 2022.3.30f1 pin came from a now-stale guide page.)
28. If a warning shows in the project's **Editor Version** column, select an installed version listed under **Installs**, then click **Open with [version number]**.
29. To deliberately open with a different version: in the **Projects** list, click the Editor version shown for the project, select the version you want, then click **Change version** to confirm. Unity may then update scripts and rebuild the project library — this can take a while. (Skip this for the Highrise Studio project — it stays on 6000.0.67f1 per the runbook pin; pin changed from 2022.3.30f1 on 2026-11-23.)
30. Do not open the project with an older Editor than the one it was saved with (downgrading can cause project errors, per Unity Learn).

## 6. Known blockers to watch for

- **No license, no open:** you cannot activate or manage a license in the Hub unless you are signed into your Unity ID (Unity Manual, online activation). If a project refuses to open, check sign-in and the Licenses list first (steps 9–12).
- **Stale license list:** use **Refresh** in **Settings** > **Licenses** (docs.unity.com/en-us/hub/manage-license).
- **Version mismatch:** a project saved in a different Editor version triggers the warning flow in steps 27–29. Our target is 6000.0.67f1 (changed from 2022.3.30f1 on 2026-11-23 — the live Studio Hub requires it) — if the Highrise Studio project was saved with a different version, install/select that exact version rather than forcing a change.
- **Long or spaced paths:** Unity Learn warns that project paths over 260 characters, or paths containing spaces, can cause errors on first open from the Hub. Keep the project folder path short and space-free.

## Gaps the official docs do not cover

- The current Hub docs describe the first-launch welcome page but do not quote its exact button labels.
- The fetched Hub docs do not state whether the sign-in form completes inside the Hub window or hands off to the system web browser — be ready for a browser window to open during step 6.
- The docs do not describe a separate Hub terms/EULA click on first launch; the only documented agreement click in this flow is **Agree and get personal edition license** in step 17, and that only appears if the license did not activate automatically.
