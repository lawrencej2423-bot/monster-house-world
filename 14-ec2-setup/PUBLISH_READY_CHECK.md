# PUBLISH READY CHECK — Monster House World

Verified locally, read-only, 2026-11-23 evening (prep crew 3).
Sources checked: `PORTAL_METADATA.md`, `publish-packet/PUBLISH_PACKET.md`,
`publish-packet/V2_UPDATE_LOG_ENTRY.md`, `publish-packet/V2_DM.txt`,
`deploy-announce/UPDATE_LOG_entry.md`, `deploy-announce/DM_note.txt`,
`repo/PASS_OFF.md`, `repo/PASS_OFF.txt`, `repo/PASTE_PROMPT.txt`, and the
image files in `~/workspace/imagine_media/`.

## 1. Creator Portal fields — PRESENT, consistent

Every field below appears **verbatim and identical** in both
PORTAL_METADATA.md and PUBLISH_PACKET.md §2/§3:

| Field | Value | Status |
|---|---|---|
| World name | REAL GAMBLERS | PRESENT |
| Category | Games | PRESENT |
| Max visitors | 20 | PRESENT |
| Room subscription | Off | PRESENT |
| Tags (10) | casino, poker, blackjack, trivia, rps, radio, haunted house, monster house, hangout, games | PRESENT (all 10, same order; single-word fallback noted if the portal rejects multi-word tags) |
| Introduction (one line) | "The Monster House is watching. Yard out front, casino inside — poker, blackjack, RPS, trivia & LJAAYY Radio." | PRESENT |
| Description | Full 3-sentence Monster House / game-floor text | PRESENT, identical in both files |
| Version | 1.0.0 | PRESENT |
| V1 release note | "V1 — The Monster House opens. Front yard under the storm, games inside: poker, blackjack, RPS, trivia, and LJAAYY Radio with LJAAYYBot & LJAAYY2." | PRESENT, identical in both files |

Note: PORTAL_METADATA.md frames name / category / max visitors as
recommendations with the final pick being the owner's; PUBLISH_PACKET.md
loads those same values as defaults so nothing stalls. That matches the
standing defaults — not an inconsistency.

## 2. Thumbnail & gallery — PRESENT, valid images

| Role | File | On disk | Size | Format check |
|---|---|---|---|---|
| Thumbnail | `~/workspace/imagine_media/media-generation-monster-house-front-yard-highr-0-177b7d33-8c04-4cd8-b867-d6eb5480c83e.webp` | ✅ | 520,932 bytes | ✅ RIFF/WEBP magic bytes (`RIFF….WEBPVP8X`) — matches the size claimed in PUBLISH_PACKET §5 exactly |
| Gallery 2 | `media-generation-monster-house-front-yard-previ-0-36b1912a-b95f-43b6-8e80-781648c95d35.webp` | ✅ | 717,178 bytes | ✅ RIFF/WEBP |
| Gallery 3 | `media-generation-monster-house-world-preview-0-05e9f0a0-d92a-48eb-95b9-67568f1391a1.webp` | ✅ | 533,502 bytes | ✅ RIFF/WEBP |

The thumbnail is the Highrise-style front-yard preview named as the pick in
PORTAL_METADATA.md. Packet already notes: these are AI preview renders (swap
in a real in-app screenshot after first upload) and if the portal rejects
WebP, convert the same files to PNG/JPG rather than re-generating.

## 3. Upload checklist & stop conditions — PARTIAL / one stop MISSING from the packet

PUBLISH_PACKET.md §1 has a step-by-step Upload checklist (Play test clean →
Upload → Project Validator fix loop, no bypassing a failing validator), plus:

- 🛑 Name clash: **PRESENT** — Stop Condition A: if REAL GAMBLERS is
  taken/clashes, STOP and report; naming a variant is the owner's decision. ✅
- 🛑 Terms / payment demand: **PRESENT** — Stop Condition B: any payment,
  new paid plan, or ungranted permission → STOP and report verbatim;
  free-only is a standing rule. A routine terms-agreement click at Publish
  is flagged as the owner's personally, not to be agreed silently. ✅
- 🛑 **Highrise sign-in: MISSING from PUBLISH_PACKET.md** — the packet never
  mentions sign-in at all (no "sign in" / "password" text anywhere in it, and
  none in PORTAL_METADATA.md either). The standing rule — the "HR Sign in"
  moment in Unity is the **owner's own password step**, never done yet, and
  the deploy must stop there for him — is recorded in PASS_OFF.txt and
  PASTE_PROMPT.txt, but **not in the checklist the deploy session will
  actually run from**. Add it as Stop Condition C before the deploy run.

## 4. V2 update materials — PRESENT

- `publish-packet/V2_UPDATE_LOG_ENTRY.md`: PRESENT — full V2 entry for
  `repo/UPDATE_LOG.md`, body **identical** to `deploy-announce/UPDATE_LOG_entry.md`.
- `publish-packet/V2_DM.txt`: PRESENT — bot-DM text **byte-identical** to
  `deploy-announce/DM_note.txt`; also reproduced in PUBLISH_PACKET.md §4b.
- `[PUBLISH DATE]` placeholder: PRESENT in the update-log entry (both copies)
  and in PUBLISH_PACKET.md §4a — it is the only placeholder, and the packet
  says to fill it at publish time. The DM text has no placeholder.
- Both files correctly state the V1 + V2 notes are **queued, not sent** —
  they go out only after a bot relaunch (both bots down since 2026-11-02,
  tokens not stored). Drafts in deploy-announce/ are marked NOT appended /
  NOT sent. Consistent.

## 5. Handoff files — PRESENT, PASS_OFF.txt is current

| File | Exists | Size |
|---|---|---|
| `repo/PASS_OFF.md` | ✅ | 10,338 bytes |
| `repo/PASS_OFF.txt` | ✅ | 14,774 bytes |
| `repo/PASTE_PROMPT.txt` | ✅ | 1,910 bytes |

PASS_OFF.txt reflects the latest verified state:
- **Exit-door rename regression: PRESENT** — it explains the exit door fired
  under the original naming, has not fired since the rename to
  `ExitDoor_Trigger`, including a retest with the spawn position read back
  and confirmed.
- **Revert plan: PRESENT** — "put the names back exactly as they were when
  it fired" (trigger object + script table back to the original name,
  visual door back to its `_Visual` name), and "repair the exit door" is
  step 1 of its remaining-work list.
- **Poker table wired: PRESENT in substance** — "The main poker table is
  wired, saved, and verified in the scene file" (script + tap handler +
  trigger presence ring, solid collider untouched). Minor: the .txt uses
  the prose name "main poker table" rather than the literal object name
  `PokerTable_Main` (the literal name does appear in PASS_OFF.md).
- **Tap test inconclusive: PRESENT** — the click test is stated as
  inconclusive (character can't be driven, ~21 units away, outside tap
  range), with the fair-test method spelled out (spawn right next to the
  table). Neither answer is treated as settled.

## Missing items

1. **Highrise sign-in stop condition is missing from PUBLISH_PACKET.md**
   (§3 above). Add a Stop Condition C to §1: if the Upload reaches the
   "HR Sign in" step, STOP — that is the owner typing his own Highrise
   password as LJAAYY; it has never been done and no one else can do it.
   Everything else in the packet is deploy-ready.

Minor (not blocking): PASS_OFF.txt refers to PokerTable_Main in prose
("the main poker table") instead of by its literal object name; the
literal name is present in PASS_OFF.md.
