# PUBLISH PACKET — Monster House World (REAL GAMBLERS)

Everything for the Upload → Portal → Release → Publish run, in execution order.
No prep needed at the moment — paste from here. Sources: `ec2-setup/PORTAL_METADATA.md`,
`ec2-setup/deploy-announce/`, `repo/UPDATE_LOG.md`.

Thumbnail: ✅ VERIFIED on disk (see §5).

---

## 1. Upload step (in Highrise Studio, on the EC2 desktop)

- [ ] Play test already clean (Builder log 0 errors) and scene saved.
- [ ] **Sign-in already done at session start** (tonight's combined flow: the owner signed
      into Highrise via the HR Sign in button right after the project opened, while he was
      present — see the door run sheet, Step 3A). If this session is separate and no
      sign-in has happened yet, get the owner to that button BEFORE running Upload;
      Stop Condition C below is the safety net, not the plan.
- [ ] Run the Upload. **Upload is pre-approved by the owner (2026-11-22) — do not ask again.**
- [ ] **Project Validator:** if the validator lists issues, fix each one in the project
      (missing/broken references, unassigned fields), re-run the validator, and repeat
      until it passes clean. Do not bypass or force past a failing validator.
- [ ] 🛑 **STOP CONDITION A — world name taken:** if Upload says the name **REAL GAMBLERS**
      is taken/clashes, STOP and report to the owner. Naming a variant is his decision.
- [ ] 🛑 **STOP CONDITION B — terms or payment:** if any step demands a payment, a new
      paid account/plan, or a permission not already granted, STOP and report verbatim.
      Free-only is a standing rule. (A routine terms-agreement click at Publish is the
      owner's personally — flag it to him rather than agreeing silently.)
- [ ] 🛑 **STOP CONDITION C — Highrise sign-in:** if any step shows the **HR Sign in**
      button or a Highrise login prompt, STOP and hand the session to the owner. He signs
      in as **LJAAYY** with his own password — never entered, stored, or typed by anyone
      else. This sign-in has never been done yet, so expect it during this run; the rest
      of the run waits for it and resumes the moment he hands control back.

## 2. Creator Portal fields (create.highrise.game) — paste verbatim

**World name:**
```
REAL GAMBLERS
```

**Introduction (one line):**
```
The Monster House is watching. Yard out front, the house looming mad — and inside, the game floor is being fitted out: poker, blackjack, RPS, trivia & LJAAYY Radio arrive in the next update.
```

**Description:**
```
Step into the front yard of the Monster House — if you dare. The house looms over the yard with glowing eyes and a mouth for a porch, under a stormy, lightning-lit sky. Tap the front door to teleport inside to LJAAYY's game floor: the tables, arena, stage, and radio booth are all in place, and the games themselves — poker, blackjack, rock-paper-scissors, trivia, and LJAAYY Radio — switch on in the next update.
```

**Category:** `Games`

**Tags (10):**
```
casino
poker
blackjack
trivia
rps
radio
haunted house
monster house
hangout
games
```
(If the portal rejects multi-word tags, use `hauntedhouse` and `monsterhouse`.)

**Max visitors per instance:** `20`

**Room subscription:** `Off`

**Thumbnail:** §5 pick. **Gallery:** the other two, in §5 order.

→ Save the world settings.

## 3. Builds → Release → Publish

- [ ] Builds tab → find the uploaded **Private** build.
- [ ] Release it with:
  - **Version:** `1.0.0`
  - **Release notes:**
    ```
    V1 — The Monster House opens. Front yard under the storm, the house mad overhead, and a front door that teleports you inside to the fitted-out game floor. The games — poker, blackjack, RPS, trivia, LJAAYY Radio — switch on in the next update.
    ```
- [ ] **Publish.** Upload ≠ Publish — the world goes public only at this click.
      If a terms agreement appears here, it is the owner's click (see Stop Condition B).

## 4. Post-publish — announce V2

**4a. Append to `repo/UPDATE_LOG.md`** (fill `[PUBLISH DATE]` — the only placeholder;
also copy `publish-packet/V2_DM.txt` to `repo/updates/V2_DM.txt`, push, and tag `v2`):

## V2 — [PUBLISH DATE] (queued, sends when the bot is relaunched)

🎉 THE MONSTER HOUSE WORLD IS LIVE — published and open in Highrise.

- **Find it:** Highrise app → **Worlds** tab → search **REAL GAMBLERS** → enter. (World name = DESIGN.md §2 default pick; confirm against the name used at upload.)
- **The front yard:** you spawn in the yard of the Monster House — ~95% film-replica facade looming over you, mad: two glowing orange eye windows (one in a dormer), open monster-mouth porch with jagged splintered teeth, crooked smoking chimney, gnarled bare trees, KEEP AWAY / BEWARE signs, walkway up to the door. Storm sky with lightning; cold moonlight on the yard, warm glow only from the house.
- **The door is a teleport:** walk up to the front door and tap it to step inside the house — exit door inside teleports you back to the yard. One world, two areas.
- **Inside — the game floor:** the stations are all in place on the interior floor — poker and blackjack tables, trivia stage, RPS arena, and the radio booth. Tonight's publish is the world itself; the game wiring switches on in the next update, and LJAAYYBot & LJAAYY2 return when they are relaunched.
- **How it got here:** built as files in the GitHub repo (lawrencej2423-bot/monster-house-world), finisher staging assembled by the automated pipeline, project opened and Play-tested in Highrise Studio on the Monster House Studio cloud machine (Builder log clean, 0 errors), then Upload → Creator Portal Release → Publish as version 1.0.0.

Status: LIVE / PUBLISHED. This V2 note is queued with the V1 note — both send to the owner's Highrise account through the bot's DMs as soon as a bot is relaunched (both bots are still down since 2026-11-02; tokens are not stored, so relaunch needs the tokens supplied again).

**4b. Send the V2 DM** (also standalone in `publish-packet/V2_DM.txt`).
⚠️ **Cannot send until a bot is relaunched** — both bots are down (tokens not stored);
the DM goes out through LJAAYY2's DM thread with the owner right after relaunch,
together with the queued V1 note.

```
🏚️ MONSTER HOUSE WORLD — UPDATE V2
🎉 YOUR WORLD IS LIVE!
✅ Published in Highrise — find it: Worlds tab → search REAL GAMBLERS → come in
✅ Front yard: the Monster House looking mad — glowing orange eye windows, mouth porch with jagged teeth, KEEP AWAY + BEWARE signs, storm + lightning, moonlight
✅ Tap the front door to teleport inside — the game floor is fitted out, and the games switch on in the next update
✅ Play-tested clean before upload (0 errors)
Come walk it — the yard first, then through the door to the game floor. 🃏
Full log: GitHub repo monster-house-world, UPDATE_LOG.md
```

## 5. Thumbnail & gallery (verified to exist, 2026-11-23)

- **Thumbnail:** `~/workspace/imagine_media/media-generation-monster-house-front-yard-highr-0-177b7d33-8c04-4cd8-b867-d6eb5480c83e.webp` ✅ (520,932 bytes — front yard, Highrise in-game style)
- **Gallery 2:** `~/workspace/imagine_media/media-generation-monster-house-front-yard-previ-0-36b1912a-b95f-43b6-8e80-781648c95d35.webp` ✅ (painterly front yard)
- **Gallery 3:** `~/workspace/imagine_media/media-generation-monster-house-world-preview-0-05e9f0a0-d92a-48eb-95b9-67568f1391a1.webp` ✅ (through the mouth porch into the interior)

Notes: these are AI preview renders, not screenshots of the built world — after the
first upload, swap/augment the thumbnail with a real in-app screenshot of the facade
from the yard. If the portal rejects WebP, convert the same files to PNG/JPG; do not
re-generate.

---

### Owner decisions still open in PORTAL_METADATA.md (defaults loaded — nothing stalls)

1. **Final world name** — REAL GAMBLERS is the documented default/recommendation;
   the final pick is the owner's at upload (PUBLISH.md §4).
2. **Category** — "Games" recommended; the docs don't name the portal's exact
   category list, so if there's no plain "Games" option the owner picks the closest fit.
3. **Max visitors** — 20 is a recommendation only; no number is set in the design
   docs (PUBLISH.md §4 leaves it to the owner).
