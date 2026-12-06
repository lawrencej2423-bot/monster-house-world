# LICENSE PREP — Unity Personal activation on the GitHub Actions runner

**Purpose:** get ahead of the finisher's *next* blocker after the Unity Hub
installer URL: the Unity license wall (runbook §1.4). Researched
2026-11-22 from official Unity docs, Unity Support, and game-ci docs
actually fetched that day (sources at the bottom). Nothing here was
edited into `finisher.yml`; no credentials were handled, requested, or
stored anywhere.

**Situation:** the owner has a personal Unity ID
(lawrence.j2423@gmail.com), Unity **Personal** tier, no paid license, no
license file yet. The finisher installs Unity Hub + Editor **2022.3.30f1**
headlessly on a `windows-latest` runner, then needs Highrise Studio
working in that editor.

---

## ⚠️ The decision this prep surfaces (read first)

The only documented CI route for Unity Personal (game-ci, §1 Route B
below) requires **three GitHub Actions secrets, one of which is the
owner's Unity account password** (`UNITY_PASSWORD`).

That collides head-on with this project's standing rule, written into
`finisher.yml`'s header and runbook §1.4/§6: *credentials are never
stored in this repo or in Actions secrets for this project, and no CI
job handles the owner's sign-in.*

So there are exactly two honest paths, and **the owner has to pick**:

- **Path A — keep the standing rule (current design).** The runner never
  gets a license. It keeps doing everything that needs no editor
  (conversion + staging artifact), and the project is *opened* on an
  interactive Windows/Mac session where the owner signed into Unity Hub
  once (runbook §8 fallback 2). No workflow change, no secrets, no
  one-time license homework beyond that one Hub sign-in.
- **Path B — owner explicitly amends the rule for Unity only.** He
  personally creates the three game-ci secrets in the repo's GitHub
  settings (he types them; nobody else ever sees or handles them), and
  the workflow gains the activate/return steps in §1. This is the
  standard game-ci setup used by many projects, but it *is* a rule
  change — do not do it silently.

Everything below documents both paths faithfully.

---

## 1. How Unity Personal activation works headlessly in CI

### 1.1 What Unity officially says (fetched, Unity Manual 2022.3 + current docs + Unity Support)

- The **primary activation method for Unity Personal is the Unity Hub**:
  sign in, then add the free personal license. [VERIFIED — Unity Manual,
  "Manage your license through the command line," 2022.3 edition]
- Unity's command-line activation/return procedures (`-serial`,
  `-username`, `-password`, `-returnlicense`) **explicitly do not apply
  to Unity Personal**: *"The following procedures don't apply to Unity
  Personal. To activate a license for Unity Personal, log in to the Unity
  Hub. To return a Personal license, log out of the Unity Hub."*
  [VERIFIED — same page, both editions fetched]
- **Manual (offline) activation no longer supports Personal seats**:
  Unity Support's manual-activation article states Personal seats
  require online sign-in and that manual activation is limited to
  Enterprise/Industry (and legacy serial) licenses. [VERIFIED — Unity
  Support, "How do I manually activate my Unity license?", fetched
  2026-11-22] — this directly weakens the older `.alf → .ulf` portal
  route for Personal (see the conflict note in §1.3).
- The **Hub CLI** (`-- --headless install …`) is documented for
  installing editors/modules only. No official Unity doc fetched
  documents a Hub headless *license* command. License handling outside
  the Hub GUI is done by the **editor binary** or the editor's bundled
  **Unity Licensing Client**, not by the Hub CLI. [VERIFIED as far as
  the fetched docs go]
- Unity's newer standalone Unity CLI (beta, Unity 6-era) does document
  `unity license activate --personal --accept-eula`, but it targets the
  new CLI/editor generation; nothing fetched ties it to a 2022.3.30f1
  pipeline. **Not relied on for this finisher.** [ASSUMED inapplicable]

### 1.2 Route B (game-ci, current docs — the working CI recipe for Personal)

Source: game-ci documentation, "Activation" page (current `docs/`
version, fetched 2026-11-22). Mental model in their words: activate the
license locally in the Hub → store the `.ulf` + credentials as GitHub
secrets → their actions activate before a build and return after.

**Secrets the workflow would need (exact names, game-ci convention):**

| Secret | Contents |
|---|---|
| `UNITY_LICENSE` | The **entire contents** of the `.ulf` license file (XML text) |
| `UNITY_EMAIL` | The Unity account email (lawrence.j2423@gmail.com) |
| `UNITY_PASSWORD` | The Unity account password — **owner types this into GitHub settings himself; never through chat, never through an agent** |

**What happens on the runner (game-ci builder/test-runner behaviour, and
the raw equivalent for our hand-rolled finisher):**

1. Write the secret's contents to the Windows license location:
   `C:\ProgramData\Unity\Unity_lic.ulf` (create the `C:\ProgramData\Unity`
   folder first). [VERIFIED path — game-ci docs list this as the Windows
   `.ulf` location]
2. Activate/reactivate it against the account with the editor's bundled
   licensing client (this is game-ci's implementation approach, not a
   Unity-documented Personal procedure):
   ```
   "C:\Program Files\Unity\Hub\Editor\2022.3.30f1\Editor\Data\Resources\Licensing\Client\Unity.Licensing.Client.exe" ^
     --activate-ulf --username %UNITY_EMAIL% --password %UNITY_PASSWORD% --include-personal
   ```
   (Env values come from the secrets above; `--include-personal` is the
   flag game-ci's client wrapper probes for, because older licensing
   clients' `--activate-all` covers only subscriptions.)
3. Run the editor work.
4. **Return the license in an `if: always()` step** so a failed run
   doesn't strand the seat: game-ci provides `game-ci/unity-return-license@v2`
   for workflows that activate separately; their builder/test actions
   return automatically. [VERIFIED — game-ci "Returning a license" page]
   - Caveat in game-ci's own words: Unity moved Personal onto
     per-organization seats, so a Personal seat left active by an
     interrupted run *does* consume a seat and later runs can fail with
     no-seats-available; recovery is releasing the stale activation from
     the Unity ID account pages. And Unity's documented Personal return
     is still "sign out of Unity Hub" — so treat the return step as
     best-effort cleanup, with the Unity ID page as the manual recovery.
   - On an ephemeral GitHub runner the machine is destroyed after the
     run regardless; the return step is about freeing the *account's*
     seat, not the machine.
5. **2FA warning:** if the Unity account ever has two-factor
   authentication enabled, credential-based activation can demand a
   6-digit code mid-run (game-ci's `unity-license-activate` tool exists
   partly to handle TOTP). Nobody can answer that inside a CI run — if
   2FA is on, expect this route to stall. [VERIFIED — game-ci
   unity-license-activate README]

**If the finisher used game-ci actions instead of raw commands**, the
equivalent shape is `game-ci/unity-activate@v2` (or builder/test-runner,
which bundle activation+return) fed by the same three secrets, plus
`game-ci/unity-return-license@v2` with `if: always()` when activation
is standalone. Our finisher installs Unity itself and doesn't use
game-ci actions today, so the raw-command form above is the realistic
patch; either way the *secrets and the one-time setup are identical*.

### 1.3 Route C (game-ci version-2 docs — the older `.alf` portal route) — CONFLICT FLAGGED

Older (still published) game-ci v2 docs describe generating the `.ulf`
*for the runner* instead of locally:

```yaml
name: Acquire activation file
on: workflow_dispatch: {}
jobs:
  activation:
    runs-on: ubuntu-latest
    steps:
      - uses: game-ci/unity-request-activation-file@v2
        id: getManualLicenseFile
      - uses: actions/upload-artifact@v4
        with:
          name: ${{ steps.getManualLicenseFile.outputs.filePath }}
          path: ${{ steps.getManualLicenseFile.outputs.filePath }}
```

Then: download the `.alf` artifact → upload it at
license.unity3d.com/manual signed in with the Unity ID → choose the
Personal option → download the `.ulf` → same three secrets as Route B.
The underlying editor commands are Unity-documented:
`-batchmode -createManualActivationFile` (make `.alf`) and
`-batchmode -manualLicenseFile <file.ulf>` (consume `.ulf`).

**Why this is not the recommended route:** Unity Support's current
manual-activation article (fetched 2026-11-22) says manual activation
of **Personal** seats is no longer supported and Personal requires
online sign-in. The portal may therefore refuse the Personal option for
the uploaded `.alf`. Route B (local Hub activation producing the `.ulf`)
is game-ci's *current* documented Personal flow, so it ranks above
Route C; keep Route C only as a try-it-and-see fallback.
[CONFLICT — game-ci v2 docs vs current Unity Support, both fetched]

### 1.4 What Path A needs instead (no secrets, current design)

Nothing in the workflow. The license wall is sidestepped, not climbed:
the runner assembles staging; a human session (owner's machine or any
interactive Windows/Mac with Studio installed) opens the project after
a one-time Hub sign-in + free personal license add (the exact clicks
are in §2, steps A1–A4 — the same clicks as Route B's setup, minus the
secret-copying). This is runbook §8 fallback 2 and remains the most
likely actual finisher path.

---

## 2. What the user personally must do once

### Path A (no rule change) — one interactive session, ~5 minutes of clicking

- **A1.** On a Windows/Mac machine with Unity Hub installed (e.g. the
  machine that will open the project), open Unity Hub and **sign in**
  with the Unity ID he just created (lawrence.j2423@gmail.com). He types
  the password himself.
- **A2.** If Unity emailed an address-confirmation link during sign-up
  (he tapped "resend confirmation email" while creating the account),
  click it in that inbox so the account is fully confirmed.
- **A3.** In Unity Hub: gear icon (**Preferences**) → **Licenses** →
  **Add** → **"Get a free personal license"** → accept the terms.
  [VERIFIED steps — Highrise Lecture 2 gives this exact fix for "No
  valid Unity Editor license found"; game-ci docs give the same clicks]
- **A4.** Done. That machine's editor is licensed. (To free the seat
  later: sign out of Unity Hub — that *is* the Personal return.)

### Path B (only if he amends the no-secrets rule) — A1–A3, plus:

- **B5.** Confirm the license file now exists at
  `C:\ProgramData\Unity\Unity_lic.ulf` on that machine (game-ci warns: a
  license can *appear* in the Hub without the `.ulf` being written —
  the Add-license flow in A3 is what creates it; don't skip it).
- **B6.** In the GitHub repo → **Settings → Secrets and variables →
  Actions**, personally create:
  - `UNITY_LICENSE` = the whole contents of that `.ulf` file (he opens
    it in a text editor and pastes it himself),
  - `UNITY_EMAIL` = lawrence.j2423@gmail.com,
  - `UNITY_PASSWORD` = his Unity password, typed by him into GitHub's
    secret field only — never spoken, never in chat, never via an agent.
- **B7.** Sign out of Unity Hub on that local machine afterwards
  (game-ci step: Hub 3.7+ has no "Return license" button for Personal;
  signing out returns the local seat so it can't block CI).
- **B8.** Repeat B5–B6 if the Personal license expires or the Unity
  version changes materially — game-ci notes Personal `.ulf` setups
  periodically need refreshing. [VERIFIED — game-ci docs/notes]

**Nobody else can do any of §2 for him**, and no step requires giving
any credential to an agent or to this repo's files.

---

## 3. Does Highrise Studio Hub add requirements beyond Unity's?

Checked against (a) the repo's own docs (runbook §1.4/§2/§6,
STUDIO_SETUP.md, PUBLISH.md, FEASIBILITY.md) and (b) Highrise's official
docs fetched 2026-11-22 (Getting Started, Beginner Guide Lectures 1–3,
Studio Hub forum release posts).

| Requirement | Beyond Unity's? | Status |
|---|---|---|
| Unity ID account + activated Unity license (Personal is enough) | No — this *is* Unity's requirement; Highrise just depends on it | [VERIFIED — Lecture 2's license fix is exactly Unity Hub sign-in + free personal license] |
| Studio Hub 0.5.4+ so project opening uses Unity Hub license activation ("Invalid License" fix: "now requires Unity Hub for license activation") | No extra license — it *reinforces* the Unity Hub route; keep Studio Hub updated | [VERIFIED — Highrise forum, Studio Hub 0.5.2/0.5.4 release post, fetched 2026-11-22] |
| Any Highrise-specific license, paid tier, or license file for Studio Hub / Studio Package | **None found** in any fetched Highrise doc; publishing is described as free | [VERIFIED as far as fetched docs go — absence noted, not proof of impossibility] |
| **Highrise account sign-in inside Unity** (Sign In button, top-left) — the *owner's* Highrise account (LJAAYY) | **YES — extra sign-in, but not a license.** Required to Play-test as himself and mandatory for Upload; ties the world to his account | [VERIFIED — Getting Started step 3; runbook §5.1/§6] |
| Creator Portal sign-in (same Highrise account) for world settings + Builds → Release → Publish, incl. personally agreeing to terms | YES — extra sign-in + personal terms agreement, release stage only | [VERIFIED — PUBLISH.md §4; runbook §6.5] |
| Studio Hub headless/CLI install or licensing | No requirement — because there is **no documented CLI/headless mode at all**; the Hub is interactive-only, which is a *capability gap*, not a license gate | [Repo claim, runbook §2 — tagged UNVERIFIED-absence there; consistent with everything fetched for this prep] |

**Bottom line for §3:** Highrise adds **no license** on top of Unity's.
It adds one **account sign-in** (Highrise account in the editor, owner's
own hands only) at the Play/Upload stage, and the Creator Portal
sign-in at release. The license problem is purely Unity's, and it is
fully described by §1–§2.

---

## 4. Workflow changes this implies (for whoever patches `finisher.yml` later)

**Path A:** none. (Optionally, a log line in the editor-open step
pointing at runbook §1.4/§8 so a future reader doesn't mistake the
license wall for a bug — the Step 3 comment already does this.)

**Path B (only after the owner's explicit rule change):**
1. Add the three secrets (§1.2) — created by the owner per §2 B6.
2. New step after editor install: write `UNITY_LICENSE` secret contents
   to `C:\ProgramData\Unity\Unity_lic.ulf`, then run the bundled
   licensing client `--activate-ulf --username … --password …
   --include-personal` with the email/password secrets as env vars
   (never inline in the YAML, never echoed).
3. New final step with `if: always()`: return the license
   (`game-ci/unity-return-license@v2` or the game-ci CLI
   `return-license`), accepting §1.2's caveat that Personal return is
   best-effort and Unity ID is the recovery route.
4. Expect failure if the account has 2FA on (§1.2 warning) — surface
   that in the run summary rather than retrying blindly.

---

## Sources (all fetched 2026-11-22)

- Unity Manual (2022.3) — Manage your license through the command line:
  https://docs.unity3D.com/2022.3/Documentation/Manual/ManagingYourUnityLicense.html
- Unity Manual (current) — same page via docs.unity.com (Personal
  exclusion from CLI procedures).
- Unity Manual — Offline (manual) license activation
  (`-createManualActivationFile`, license.unity3d.com/manual,
  `-manualLicenseFile`).
- Unity Support — "How do I manually activate my Unity license?"
  (manual activation limited to Enterprise/Industry; Personal requires
  online sign-in): https://support.unity.com/hc/en-us/articles/4401914348436-How-do-I-manually-activate-my-Unity-license
- game-ci documentation — Activation (current docs: local-Hub `.ulf`
  route, `C:\ProgramData\Unity\Unity_lic.ulf`, secrets UNITY_LICENSE /
  UNITY_EMAIL / UNITY_PASSWORD, sign-out returns Personal):
  https://github.com/game-ci/documentation/blob/HEAD/docs/03-github/02-activation.mdx
- game-ci documentation — Activation (version-2 docs: `.alf` route via
  `game-ci/unity-request-activation-file@v2`).
- game-ci — Returning a license (builder/test-runner return
  automatically; `game-ci/unity-return-license@v2`; Personal per-org
  seats; Unity ID recovery): https://game.ci/docs/github/returning-a-license/
- game-ci — unity-license-activate README (2FA/TOTP caveat for
  credential-based activation).
- Highrise — Getting Started with Highrise Studio (Sign In in Unity;
  Studio Hub installs Unity + Studio Package):
  https://liveops-create.highrise.game/learn/studio/basics/getting-started
- Highrise — Beginner Guide, Lecture 2 (Unity 2022.3.30f1; "No valid
  Unity Editor license found" fix = Hub sign-in + free personal license):
  https://create.highrise.game/learn/studio/create/beginner-guide/lecture-two
- Highrise forum — Studio Hub 0.5.2/0.5.4 release post (0.5.4 "Invalid
  License" fix: project opening now requires Unity Hub for license
  activation): https://createforum.highrise.game/t/studio-hub-0-5-2/1469
- Project docs — `12-finisher/FINISHER_RUNBOOK.md` §1.4/§2/§6/§8,
  `.github/workflows/finisher.yml` (Step 3 license comment; no-secrets
  standing rule), `design-docs/STUDIO_SETUP.md`, `design-docs/PUBLISH.md`,
  `design-docs/FEASIBILITY.md`.
