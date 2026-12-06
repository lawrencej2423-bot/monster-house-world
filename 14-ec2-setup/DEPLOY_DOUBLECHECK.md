# DEPLOY DOUBLE-CHECK — door revert sheet × publish packet × PASS_OFF.txt

Independent cross-check of the two documents tonight's desktop sessions
execute from, against the latest verified state in
`repo/PASS_OFF.txt`. Read-only check; nothing on the box was touched.

**Headline: 2 FLAGs — neither sheet schedules the sign-in-first step, and
the publish packet's listing copy still advertises live games, which
contradicts tonight's publish-without-games decision. Everything else
passes. Both flags are fixable in minutes before the session starts.**

---

## 1. Order of operations / sign-in-first — ⚠️ FLAG

The owner's instruction tonight: his Highrise sign-in happens **FIRST**,
at the start of the desktop session while he is still present; after
that he can hang up and the rest finishes without him.

- **Publish packet, Stop Condition C** covers the sign-in correctly in
  substance (stop, hand the session to the owner, he signs in as LJAAYY
  with his own password, run waits and resumes). But as written it is a
  *reactive* stop inside §1 (Upload) — i.e., the packet expects the
  prompt to surface mid-run, at Upload time. If the driver runs the
  packet literally, after the door run, with the owner already gone,
  Condition C fires at Upload with nobody available to sign in and the
  session stalls. The packet nowhere implements sign-in-first.
- **Door revert sheet** contains no Highrise sign-in step at all. That
  is not a contradiction for the door work itself (editor + Play test
  needs no Highrise auth), but it means neither sheet, as written,
  schedules the owner's one moment.
- **Compatible combined flow (what the driver must actually run):**
  1. Door sheet Step 1 — Fleet Manager connect (password TYPED).
  2. Door sheet Step 2 — script backup + transfer + verify.
  3. Door sheet Step 3 — open MonsterHouse in Unity 6000.0.67f1.
  4. **→ INSERT HERE: click "HR Sign in" in the Unity toolbar; the
     owner signs in as LJAAYY himself. This is the sign-in-first
     moment, while he is still on the call.** Then he may hang up.
  5. Door sheet Steps 4–11 — renames, save, spawn test, restore,
     verify, report.
  6. Publish packet §1–§3 — Upload (Condition C remains the safety net
     if a login prompt reappears), portal fields, Release, Publish.
- Residual risk, stated plainly: the door run closes and reopens Unity
  (sheet Steps 6, 7, 9). The sign-in is app-level, not scene state, and
  the Unity Hub sign-in persisted across closes all day, so it is
  expected to persist — but if the HR sign-in does **not** survive to
  the Upload step, Condition C fires there and the owner must be
  reachable. Nobody else can do that step for him.

**Verdict: FLAG — no contradiction in substance, but the reordering
exists in neither sheet. The session driver must insert the sign-in at
door-sheet Step 3, before the owner hangs up.**

## 2. Door sheet vs PASS_OFF.txt — ✅ PASS

- **Names:** PASS_OFF's firing arrangement = trigger object + script
  table both `TeleportDoor_InteriorExit`, visible door
  `TeleportDoor_InteriorExit_Visual`. Sheet: reverted script's DOORS
  key is `TeleportDoor_InteriorExit` with `ExitDoor_Trigger` at 0
  occurrences (Step 2 verifies on-box); Step 4 renames the root trigger
  `ExitDoor_Trigger` → `TeleportDoor_InteriorExit`; Step 5 renames the
  BuiltWorld clone → `TeleportDoor_InteriorExit_Visual`. Exact match.
- **Positions:** trigger (220, 0, 1) scale (3, 3, 2) (Step 4) ✓;
  spawn test (220, 0, 0.9) with mandatory Inspector read-back (Step 7) ✓;
  FIRED judged by character in the yard at ~(20, 0, 21.5) (Step 8) ✓;
  restore SpawnPoint (20, 0, 3) with read-back (Step 9) ✓. All match
  PASS_OFF, including judging by character location, not logs.
- **Save method:** close Unity via X → "Scene(s) Have Been Modified" →
  Save (Steps 6 and 9); the sheet explicitly warns File > Save does
  NOT persist through Fleet Manager RDP. Matches PASS_OFF exactly.
- **Scene-file verification counts (Step 10):** `TeleportDoor_InteriorExit`
  ×2 (BuilderTemplates template + scene-root trigger),
  `TeleportDoor_InteriorExit_Visual` ×1, `ExitDoor_Trigger` ×0, counted
  as exact `m_Name:` matches with the substring-overcount caution.
  Consistent with PASS_OFF's naming history.
- **Expected test-Play state:** builder line "0 placed, 203 skipped,
  0 missing-template, 0 invalid, 0 errors", Console 0 errors (Step 8) —
  matches PASS_OFF's clean-Play description.
- **Failure discipline:** stop, restore SpawnPoint, save, report, no
  in-session improvisation — matches PASS_OFF's "copy it, don't
  improvise around it."

## 3. Publish packet vs PASS_OFF.txt

- **Portal fields — ✅ PASS:** name REAL GAMBLERS, category Games,
  max visitors 20, room subscription Off, version 1.0.0 (§§2–3) —
  identical to PASS_OFF's deployment section.
- **Stop conditions — ✅ PASS:** A (REAL GAMBLERS name clash → stop,
  variant is the owner's decision), B (terms/payment demand → stop,
  free-only; a Publish terms click is the owner's), C (Highrise
  sign-in → stop, owner's own password, never done yet). All three of
  PASS_OFF's stop reasons are present.
- **Precondition — ✅ PASS:** §1's first checkbox (clean Play test,
  scene saved) is exactly what the door run's Steps 8–10 leave behind,
  and the door sheet's Step 11 ("No upload in this run") keeps the two
  runs cleanly separated, in PASS_OFF's order: door repair → clean
  check → upload/publish.
- **Post-publish — ✅ PASS:** §4's V2 log entry and DM are marked
  queued, not sent, pending a bot relaunch — matches PASS_OFF (both
  bots down since 2026-11-02, tokens not stored).
- **Tonight's no-games decision — ⚠️ FLAG:** the packet nowhere states
  tonight's scope (publish WITHOUT the remaining game wiring; games =
  next update). Worse, its copy asserts the opposite:
  - §2 Description: "…teleport inside to LJAAYY's game floor: poker,
    blackjack, rock-paper-scissors, trivia, and LJAAYY Radio — **all
    hosted live by LJAAYYBot and LJAAYY2**."
  - §3 Release notes: "…games inside: poker, blackjack, RPS, trivia,
    and LJAAYY Radio with LJAAYYBot & LJAAYY2."
  - §4a/§4b V2 copy: the game floor "ready for LJAAYYBot and LJAAYY2",
    "the tables are all in there."
  Tonight's published world has only the main poker table wired (its
  tap behavior still unverified), the other stations unwired, and both
  bots offline. As written, the packet would publish a listing that
  promises live, bot-hosted games the world does not have yet.

## 4. Dependence on methods already proven false — ✅ PASS

Neither sheet relies on any disproven method; the door sheet actively
guards against them:

- **File > Save** — door sheet forbids it, uses close-Unity → Save. ✓
- **Pasting the RDP password** — door sheet Step 1: TYPE it, never
  paste; password referenced only by its Parameter Store path. ✓
  (The packet's "paste verbatim" refers to portal text fields in the
  Creator Portal, not the Fleet Manager password form — not the
  proven-false case.)
- **Runtime building** — neither sheet uses it; the door sheet expects
  the vestigial builder to report 0 placed / 203 skipped. ✓
- **Scripts on stamped clones** — the door sheet keeps the script on
  the fresh scene-root object and the BuiltWorld clone as visuals
  only, matching the clone-vs-fresh rule. The packet attaches no
  scripts. ✓
- **AWS root-email sign-in** — door sheet Step 1 uses the Builder ID
  route, the one that works. ✓
- **Judging teleports by Lua logs** — door sheet judges by character
  location, per PASS_OFF. ✓

---

## Must fix before the session starts

1. **Sign-in timing (coordination, no file edit strictly required):**
   the driver runs the combined flow in §1's order above — owner's
   Highrise sign-in inserted immediately after the project opens
   (door sheet Step 3), while he is still present. Do not run the
   publish packet as written after he has hung up and expect
   Condition C to save the run; there would be nobody to sign in.
2. **Listing copy vs no-games scope (content):** before the Publish
   click, reconcile the packet §2 Description and §3 Release notes
   (and the §4 V2 texts that mirror them) with tonight's decision —
   either trim them to what is actually live tonight (yard, house,
   doors, interior; games land in the next update; bots relaunch
   separately) or get the owner's explicit waiver to publish the
   aspirational copy as-is.

Nothing else blocks. Door sheet: fully consistent with the verified
state. Packet fields and stop conditions: fully consistent. No step
in either sheet depends on a method already proven false today.
