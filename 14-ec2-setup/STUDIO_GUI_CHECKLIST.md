# STUDIO GUI CHECKLIST — Monster House World: Project → Play → Upload → Publish

The click-by-click list for the one interactive Studio session. One action
per line. Labels in `code style` are the exact words Highrise's official
docs use — where the docs give no label, the step says "per runbook"
(our own FINISHER_RUNBOOK.md / BUILDER.md) instead of guessing.

**Before step 1:** Unity 6000.0.67f1 + Highrise Studio Hub are installed (pin changed 2026-11-23 — the live Studio Hub requires 6000.0.67f1; previously 2022.3.30f1),
and the staged project folder is on the machine (`Assets/Scripts`,
`Assets/UI`, `Manifests`, plus the generated `Placements.lua` inside
`Assets/Scripts`). The owner (LJAAYY) does the sign-ins and the terms /
Publish clicks himself — nobody else's credentials work.

---

## A. Create the project in Studio Hub

1. Open Highrise Studio Hub.
2. Click `New Project`.
3. Choose the **Basic Template**.
4. Name the project.
5. Set the file location (the docs mark this optional).
6. Click `Create Project`.
7. Wait for the project to load in Unity (this can take a few minutes).
8. Skip the Welcome / Tutorials window if it appears.
8a. In File Explorer, open the new project's folder and confirm
    `Library\Highrise\hr` exists — that proves the Highrise Studio
    Package is in the project (per runbook §2.4 / §4.1). If it is
    missing, stop and report it: the project has not been through
    Studio Hub properly.

> Source: Highrise — Getting Started with Highrise Studio, Step 2
> (https://liveops-create.highrise.game/learn/studio/basics/getting-started);
> Beginner Guide, Lecture 3 (project opens in Unity; Welcome/Tutorials
> window may be skipped).

## B. Sign in to Highrise inside Unity

9. In Unity, click the `Sign In` button (top-left corner of the editor).
10. Sign in with the owner's own Highrise account (LJAAYY) — the owner
    types his own credentials; a verification code may be sent at that
    moment.

> Source: Getting Started, Step 3 ("Sign in to your Highrise account via
> the `Sign In` button"); Lecture 3 (Sign In button location, top-left).
> The credential details are per runbook §5.1 — the docs don't spell
> them out.

## C. Get the staged Assets into the project

11. In File Explorer, open the staged project's `Assets` folder.
12. Copy the staged `Assets/Scripts` and `Assets/UI` contents into the
    new project's `Assets` folder.
13. Switch back to Unity and wait while it imports the files.
14. In the **Project** panel, confirm the copied scripts appear.
14a. Confirm the staged `Placements.lua` is the `--interior-wins`
    build: the duplicated game stations must sit at their interior
    coordinates (e.g. `PokerTable_Main` at x≈207.5, inside the house —
    not x=7.5 in the yard). If it is the default build instead, re-run
    the converter with `--interior-wins` before continuing (per
    runbook §7).

> Source: per runbook §3.2 / §4.2. **The official docs do NOT cover
> copying staged files into a fresh Basic Template project.** Their only
> related page, "Importing an Existing Project," covers opening a whole
> existing project with Studio Hub's `Open Project` button instead —
> a different flow. The folder layout itself (scripts under `Assets/`)
> matches the example structure in Lecture 3.

## D. Set up the scene: WorldBuilder, BuilderTemplates, Placements

15. Right-click in the **Hierarchy** panel.
16. Select **3D Object > Create Empty**.
17. Rename the new empty object to `WorldBuilder`.
18. Click `WorldBuilder` in the Hierarchy to select it.
19. Drag the `builder.lua` script onto `WorldBuilder` in the
    **Inspector** panel.
20. Right-click in the Hierarchy and select **3D Object > Create Empty**
    again.
21. Rename this second object to `BuilderTemplates`.
22. With `BuilderTemplates` selected, untick its active checkbox in the
    Inspector so it stays inactive.
23. Under `BuilderTemplates`, add one child object per asset key the
    Placements module uses (stock them from the Studio catalog /
    primitives, per `06-assets/ASSETS_GUIDE.md`).
24. For the facade parts, stock these six unit primitives:
    `UnityBox`, `UnityThinBox`, `UnityCylinder`, `UnityCone`,
    `UnityPrism`, `UnityPointLight`.
25. Confirm the module script named exactly `Placements` is in the
    project (the builder loads it with `require("Placements")`).

> Sources: the click mechanics are official — "Scripting a GameObject"
> (create empty via Hierarchy right-click → **3D Object > Create Empty**;
> drag the script onto the object in the Inspector) and "Writing Your
> First Script" (script types include **Module**). The object names
> `WorldBuilder` / `BuilderTemplates`, the template-stocking rule, and
> the `Placements` module name are **per runbook §4.3 and BUILDER.md —
> the official docs do not cover them.**
> Also per runbook (docs silent): after the first build, set the facade
> "rest"-layer parts inactive in the scene (default state is monster),
> and apply the sky/moonlight/lightning setup per
> `11-atmosphere/ATMOSPHERE.md` — neither is in Placements.

## E. Play-test and read the Builder log

26. Click the **Play** button on the top toolbar.
27. Open the **Console** panel and read the log lines starting with
    `[Builder]`.
28. Confirm the final summary line shows `0 errors` and accounts for
    all 203 placements.
29. If `MISSING TEMPLATE` lines appear, write down the asset keys named,
    exit Play, stock those keys (back to step 23), and Play again.
29a. If `INVALID` lines appear, they name broken manifest entries: fix
    the manifest in the repo, re-convert, re-copy — never hand-edit
    the generated `Placements.lua` (per runbook §5.2).
30. In the Game view, walk the world: spawn → walkway → KEEP AWAY /
    BEWARE signs → the facade (two orange eyes, mouth porch, teeth) →
    front door → teleport inside → poker / blackjack / trivia / RPS /
    radio stations → exit door back out.
31. Keep watching the Console for Lua errors the whole walk-through.

> Sources: Play button and Console are official (Getting Started Step 3;
> Lecture 3 — the Console shows errors and warnings; Game view can be
> switched to Simulation to pick a device model). The `[Builder]` log
> format, the `0 errors` clean state, and the `MISSING TEMPLATE` /
> `INVALID` meanings are **per runbook §5.2 and BUILDER.md — the
> official docs do not cover them.** The walk-through list is per
> runbook §5.3 (PUBLISH.md Layer A).

## F. Exit Play and save

32. Click the **Play** button again to exit Play Mode.
33. Save the scene (Ctrl+S).

> Source: Beginner Guide, Lecture 14 — "Make sure you exit **Play Mode**
> before uploading your world. You can't upload while the game is
> running." Saving the scene first is per runbook §5.4.

## G. Upload

34. Confirm you are still signed in to the Highrise account in Unity.
35. Click the `Upload` button (top-right corner of the interface).
36. If the **Project Validator** window pops up, click `Fix`, clear
    every issue it flags, then click `Upload` again.
37. In the **Upload World** window, choose **Upload World** to create a
    new world (first upload only — later builds choose **select world**
    and pick this same world; never create a second one).
38. Give the world a name.
39. Confirm the settings.
40. Click **Upload World**.
41. Wait until the upload completes and look for the success message.

> Source: Beginner Guide, Lecture 14, "Preparing Your Game for Upload"
> (exit Play Mode; be logged in; `Upload` at the top right; "If the
> 'Project Validator' window pops up, click 'Fix'"; in the **Upload
> World** window choose **select world** or **Upload World**; wait for
> the success message). Also "Publish Your World" (Studio docs):
> click **Upload**, name the world, confirm settings, click
> **Upload World**. The "never create a second world" warning is per
> runbook §6.3.

## H. Creator Portal: world info + private test

42. On the world's Creator Portal page (you are redirected there after
    upload), enter the name, introduction, and additional info.
43. Choose a category for the world.
44. Add tags.
45. Set the maximum number of visitors per instance.
46. Update the world thumbnail and add images to the gallery.
47. Before releasing, test the uploaded build in the Highrise app under
    the Worlds tab, and with an invited member — it is private (owner +
    invited members only) until released (per runbook §6.4).

> Source: Lecture 14, "Customizing Your World Information" (name /
> introduction / info, category, tags, max visitors, thumbnail and
> gallery) and "Adding Members for Testing." Upload ≠ publish is also
> stated in "Publish Your World": unreleased builds stay private.

## I. Release and Publish (Creator Portal)

48. Go to the world's dashboard on the Creator Portal and click the
    world.
49. Go to the **Builds** tab.
50. Find the **Private** build and click `Release`.
51. Agree to the terms and conditions — the owner's own click.
52. Give the world the version number `1.0.0`.
53. Add release notes (optional).
54. Click `Publish`.

> Source: Getting Started, Step 6 ("Go to **Builds** and click
> `Release`… Click `Publish`"; "You cannot publish a world with no build
> uploaded") and Lecture 14, "Releasing Your World Publicly" (Builds
> tab → Private build → **Release** → agree to terms → version number
> e.g. 1.0.0 → optional release notes → **Publish**).

---

## What the official docs do NOT cover (gaps, named plainly)

1. **Copying staged Assets into a fresh project** — docs only document
   opening a whole existing project (`Open Project`). Section C is per
   runbook.
2. **The `WorldBuilder` and `BuilderTemplates` objects** — names, the
   inactive rule, and stocking one template per asset key are our
   builder's design (BUILDER.md), not Highrise documentation.
3. **The `Placements` module** — its exact name and the
   `require("Placements")` loading are per runbook/BUILDER.md. (Docs do
   confirm Module is a real Lua script type.)
4. **The `[Builder]` Play log** — the `0 errors` target, placement
   counts, and `MISSING TEMPLATE` / `INVALID` lines are per
   runbook/BUILDER.md.
5. **Facade layer state and atmosphere** — setting rest-layer parts
   inactive, plus the sky/moonlight/lightning setup, are per runbook
   §4.4–§4.5; not in Placements and not in the docs.
6. **Which sign-in the upload needs, end to end** — docs say "sign in,"
   but the full picture (owner's Highrise sign-in in Unity + Unity
   license sign-in for the editor + same owner account in the Creator
   Portal) is assembled in runbook §6.

## Doc sources used

- Getting Started with Highrise Studio —
  https://liveops-create.highrise.game/learn/studio/basics/getting-started
- Beginner Guide, Lecture 3: Creating Your First Project —
  https://create.highrise.game/learn/studio/create/beginner-guide/lecture-three
- Beginner Guide, Lecture 14: Publishing Your Game —
  https://create.highrise.game/learn/studio/create/beginner-guide/lecture-fourteen
- Publish Your World —
  https://production-create.highrise.game/learn/studio/distribute/publishing-world
- Scripting a GameObject —
  https://create.highrise.game/learn/studio/create/scripting/advanced/scripting-a-gameobject
- Writing Your First Script —
  https://rc-create.highrise.game/learn/studio/create/scripting/writing-your-first-script
- Importing an Existing Project —
  https://create.highrise.game/learn/studio/create/projects/importing-an-existing-project
- Project reconciled against: `12-finisher/FINISHER_RUNBOOK.md` (§§3–6)
  and `05-builder/BUILDER.md` in the monster-house-world repo.
