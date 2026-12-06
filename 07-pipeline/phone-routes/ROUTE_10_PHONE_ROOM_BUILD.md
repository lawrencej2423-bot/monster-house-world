# ROUTE 10 — The Phone-Only Room Build, Optimized

**Deliverable (changed from Studio World to Room):** a decorated Highrise **Room** named **REAL GAMBLERS**, built entirely in the iPhone app's design mode. Faceless's hands are on the phone; Jett directs every placement from the design spec. No computer, no Studio, no cloud anything.

**Source design:** `~/workspace/highrise-bot/world-building/DESIGN.md` (casino lounge, 40×30 grid, zones A–F, bot stations §5). This file adapts that spec to what the phone editor can actually do and turns it into a tap-by-tap script.

---

## 1. What changes when a Studio World becomes a phone Room (adaptations)

Read these first — they decide how the build runs:

1. **One fixed shell, chosen once.** A Room's size and style are picked at creation and **can never be changed afterward** (Support: "How do I create a new Room?"). So: create the **largest room size offered**. The DESIGN.md 40×30 grid becomes *relative* directions (back wall = "north"/stage end, entrance end = "south", left/right from the entrance looking in) instead of literal tiles. The layout proportions carry over; exact coordinates become "against the back wall, centered," "two steps left of center," etc.
2. **Only furniture Faceless already owns can be placed.** Design mode shows *your collection* — you search your own inventory by name; if you don't own it, it isn't there (Support: "How Do I Design My Room…"). Every step below gives a **search term + a fallback**. Missing pieces go on a shopping list (Shop / Marketplace / trades / Grabs / event rewards are the sources — Support: "How do I decorate my Room?") and the build proceeds with the fallback. **Do not stop the build for a missing item.**
3. **No Lua, no named anchors, no scripted screen.** Bot "stations" (§5 of DESIGN.md) become *physical markers only*: a gold-ish rug/disc item or a distinctive chair placed where each bot should stand. The bots themselves still join by room ID and are directed to stand at the marker — stationing stays presentational, exactly as the design already assumed.
4. **Mezzanine (Zone F) is faked or deferred.** A standard Room is one floor. The editor *can* stack items vertically (Item Menu axis switch — Support's design article explicitly mentions building "lofty towers" this way), so a raised stage platform is feasible with blocks/platform items **if he owns them**. A full VIP mezzanine with stairs is the slowest, fiddliest part on a phone: **v1 cuts it** — VIP becomes a roped-off corner lounge on the main floor (same furniture, same "VIP" sign). Stacked-platform VIP is a v2 project.
5. **Custom spawn point and layout changes are Upgraded Room features.** Support ("How do I decorate my Room?") says *Upgraded Rooms* let owners change layout, set custom spawn points, and adjust lighting. If the new room isn't upgraded, players spawn at the room's default entry — so the layout below puts the Entry/Welcome zone **at the default spawn end** and the stage at the far end, which works either way. If the room is upgraded, set the custom spawn to the entry zone center and use the lighting controls per zone.
6. **Signs are text/letter items or named decor from inventory**, not typed text panels. Where DESIGN.md wants a neon sign ("POKER", "LJAAYY RADIO"), the phone equivalent is: search inventory for `sign`, `neon`, `letters`, or a marquee-style item; fallback = a distinctive lamp + the zone's furniture grouping reads as the sign. The room **name and description** (set at creation / Edit Room) carry the branding text instead — description gets the how-to-play text the WelcomeSign would have carried.

---

## 2. Division of labor — the fastest way two people build with one phone

**Roles**
- **Faceless (hands):** taps only. Creates the room, enters design mode, searches the term Jett calls, drags the item where Jett says, taps Save at checkpoints. Says one word — "done" — or sends a screenshot when asked. He never has to decide anything mid-build; every decision is pre-made in §3.
- **Jett (director):** calls the build in **batches of 3–5 placements** (one message or one voice stretch = one batch), each placement stated as: *search term → which item → where (zone direction + landmark) → rotate/sit facing*. Jett tracks the checklist in §4, calls corrections from screenshots ("same table, slide it left until it lines up with the rug edge"), and owns the shopping list for missing items.

**Ground rules that make it fast**
1. **Save after every zone** (Save icon, top right of design mode). A crash or a call then costs at most one zone (~10 min), never the whole room. Never hit **Exit** (left corner) — Exit throws away *all* unsaved changes; **Undo** only reverses the last tweak (Support: design article).
2. **Furniture first, fiddling last.** Place everything in a zone at "close enough," screenshot, then do one correction pass per zone. Perfection-per-item is what makes phone builds take 4 hours.
3. **Group move is the correction tool.** Design mode can group furniture to move several pieces at once, and has undo/redo (Support: "How do I decorate my Room?") — use grouping to shift a whole pit instead of nudging chairs one by one.
4. **Rotate on placement, not after.** Set each seat's facing as it's dropped (chairs face the table; podiums face each other). Facing errors are the #1 correction-pass cost.
5. **If a search term finds nothing:** say the term out loud, Jett logs it on the shopping list and immediately calls the fallback. Zero browsing the Shop mid-build.
6. **Designers can be added later, not needed for v1.** Room settings can add up to 50 designers, who can enter design mode and place/move/remove furniture *simultaneously*, and designers/moderators can always enter even when the room is full (Support: "How do I add moderators and designers to my Room?"). Useful if a friend with a big inventory helps later — note: furniture a designer places **stays that designer's property** and returns to them if removed, so core tables should always be placed from Faceless's own inventory.

---

## 3. The tap-by-tap build script

Conventions: **Pencil icon** (corner of screen) = enter design mode. In design mode: bottom menu = your furniture; **filter icons next to "All"** filter furniture vs floors/walls; **search bar** finds owned items by name; **drag** to place; tap a placed item for its **Item Menu** (move-axis switch, rotate, Change State on some items); **Save** = top-right icon; **Undo** = reverse last tweak. (All per Support: "How Do I Design My Room and Add More Furniture?")

Directions: stand at the room's entry end looking in. **Back wall** = far end (stage end). **Left** = poker/RPS side. **Right** = lounge/radio side. **Center aisle** = the walkway from entry to back wall — kept empty the whole build, per the design's hard rule.

### Phase 0 — Create the room (≈5 min, Faceless taps, Jett confirms choices)
1. Profile → **Creations** tab → **Create a Room**. (Support: create article, step 1.)
2. **Size: pick the largest offered.** Style: the darkest / most "club-like" shell available. ⚠️ Size cannot be changed later — this is the one irreversible tap in the whole build.
3. **Name:** `REAL GAMBLERS`. **Description:** "Poker • Blackjack • RPS • Trivia — whisper a bot or say !help. !poker / !blackjack / !rps / !trivia to play. Cashouts are whispered." (This replaces the design's WelcomeSign text.)
4. Tap **Create**. Enter the room. **Screenshot #0** (empty room) → send to Jett so directions get calibrated to the actual shell shape.

### Phase 1 — Floors & walls (≈10 min)
5. Pencil icon → design mode → tap the **floors/walls filter icon** next to "All."
6. Floor: darkest wood or black floor he owns for the main field. If he owns a red or patterned carpet/rug big enough, reserve it for the aisle (Phase 2, step 9) — don't lay it yet.
7. Walls: darkest wall option; if an accent wall option exists, put it on the **back wall** only (stage backdrop).
8. **Save.** Screenshot #1.

### Phase 2 — Zone A: Entry (≈10 min)
9. Search `rug` (fallback: `carpet`, `mat`): lay the runner from the entry straight toward the back wall — this *is* the center aisle. Nothing goes on top of it, ever.
10. Search `plant` (fallback: `palm`, `tree`): one planter each side of the entry, just off the runner.
11. Search `bench` (fallback: `chair`): one bench left of entry, one right, both **facing into the room**.
12. Search `sign` (fallback: `poster`, `frame`, `neon`): the biggest sign/wall item he owns, on the wall above/beside the entry if wall items are placeable there — this is the marquee spot. If nothing fits, skip; the room name carries it.
13. **Save.** Screenshot #2 (from entry, looking in).

### Phase 3 — Zone B2: Blackjack pit, center-back of the floor (≈10 min) — build the hero pit first
14. Search `table` and pick the closest to a blackjack/card table (fallback: any long/oval table). Place it **center of the room, closer to the back wall**, long side facing the entry.
15. Search `chair` / `stool`: place **5–7 seats along the entry-facing side** of the table, all facing the table. Leave the back side empty — that's the dealer's side.
16. Bot marker: search `rug` (small round, fallback: `mat`, `disc`-like decor): place one small distinctive rug **behind the table (back-wall side), centered** = **LJAAYYBot's dealer spot**.
17. Search `lamp` (fallback: `light`, `chandelier`): one hanging/standing light item over the table if owned.
18. **Save.** Screenshot #3 (overhead-ish angle from entry).

### Phase 4 — Zone B1: Poker pit, back-left (≈10 min)
19. Search `table`: round/oval table (fallback: any table) in the **back-left corner area**, clear of the aisle.
20. Seats: **6–8 chairs around it**, all facing in — use the group/rotate as placed.
21. Bot marker: small rug on the **far side of the table from the entry** = **LJAAYY2's poker host spot**.
22. Second table only if he owns one and the room feels empty: same setup, one table-length toward the entry from the first. Otherwise skip — v1.1.
23. **Save.** Screenshot #4.

### Phase 5 — Zone B3: RPS circle, front-left (≈5–10 min)
24. Search `rug`: the roundest rug he owns (fallback: any round decor/mat) at **front-left**, clear of the aisle.
25. Search `podium` (fallback: `stand`, `table` small, `block`): two small stands **opposite each other across the rug**, facing each other.
26. Search `stool`: 4 stools around the outside of the rug (front/back/left/right).
27. **Save.** Screenshot #5.

### Phase 6 — Zone D: Stage, back wall (≈10–15 min)
28. Platform attempt (only if he owns stackables): search `block` / `platform` / `stage` — lay a low platform **against the back wall, centered-right of the blackjack table's line**; use the Item Menu **axis switch** to raise/stack pieces vertically. If he owns nothing stackable, the "stage" is floor-level: a distinct rug defines it. Either way it reads fine in v1.
29. Search `screen` (fallback: `tv`, `frame`, biggest wall item): centered on the back wall above the platform = the trivia screen spot.
30. Search `speaker`: one each side of the screen/platform (fallback: `lamp` pair, or skip).
31. Leave the floor **in front of the stage completely empty** — that's the trivia audience space; it's a feature, not a gap.
32. **Save.** Screenshot #6 (from entry — check the stage, blackjack, and poker are all visible in one shot; that's the design's sightline test).

### Phase 7 — Zone E: Radio corner, back-right (≈10 min)
33. Search `dj` (fallback: `desk`, `booth`, `table` + `speaker`): DJ desk in the **back-right corner**, facing the room.
34. Search `speaker`: flank the desk if any remain unplaced.
35. Search `rug` / `mat`: a checkered or bright mat **in front of the desk** = dance floor.
36. 2–4 stools around the dance floor edges. Bot marker: none needed — a bot standing behind the desk is hidden by it, which the design already treats as fine for the idle/radio station.
37. **Save.** Screenshot #7.

### Phase 8 — Zone C: Chill lounge, right side (≈10 min)
38. Search `sofa`: L-shaped or straight sofa, **right wall, mid-room**, facing into the room; second sofa (if owned) facing it or the stage.
39. Search `chair` (armchair-style): two, angled at the sofa ends.
40. Search `table` (small/coffee): one low table in front of the sofa; search `rug`: one big rug under the whole set.
41. Search `bar` (fallback: `counter`, `shelf` + stools): along the right wall toward the back; 3–5 stools along it, facing the wall/counter. Shelf with bottle-style decor behind it if owned.
42. Search `plant`: one tall plant at each end of the lounge — these are the visual wall between lounge and casino floor.
43. **Save.** Screenshot #8.

### Phase 9 — VIP corner (the v1 mezzanine substitute) (≈5 min)
44. In the **front-right corner** (near entry, right side): search `rope` (fallback: `plant` pair, `divider`, `screen`): mark off a small corner section.
45. Inside it: the best remaining sofa/chairs + one small table. Search `sign` / `frame`: one gold-ish wall item above it = the "VIP" marker.
46. **Save.** Screenshot #9.

### Phase 10 — Lighting, polish, final save (≈10 min)
47. Walk the room as a player (exit design mode): entry → aisle → every pit. Note anything blocking the aisle or a table's standing ring; re-enter design mode and fix with **group move**, not one-by-one nudges.
48. If the room is an **Upgraded Room**: set the custom spawn point to the entry-zone center and adjust lighting warm/dim overall (Support: decorate article). If not upgraded, skip — layout already assumes the default spawn.
49. Room settings pass (info panel → tap room name → **Edit Room**; Support: "How do I change who can enter my Room?"): Access = **Everyone** for a public games room; set the room thumbnail/photo from room settings (owners set it there; photos are reviewed before appearing publicly — Support: decorate article).
50. **Final Save.** Final screenshot set: entry view, casino floor view, stage view.

**Total placements:** ≈55–70 items — deliberately the same count as the Studio design, minus mezzanine structure and second poker table optionality.

---

## 4. How Jett watches progress (three layers, most reliable first)

1. **Screenshots after every phase (primary).** Faceless sends the numbered screenshot at each Save checkpoint (§3). Clean shots: iPhone screenshot shortcut; to hide the chat bar and buttons first, **Settings → Accessibility → turn on "Hide Room UI on Double Tap,"** then double-tap the room (Support: "How do I decorate my Room?" — this feature is documented for exactly this). Jett checks each shot against the zone checklist (item present? facing right? aisle clear? ring around table clear?) and calls the correction batch before the next phase starts. This is the ground truth for *layout*.
2. **Bot presence check (once the bots are relaunched).** The bots are currently **down** (since the Nov 2 host restart; tokens are not stored, so relaunch needs Faceless present to supply each token once — known standing state). After relaunch: Jett sends a bot to this room's ID, and co-presence is verified **by whisper, not DM** (whisper proves the bot is really in the room with you; a DM only proves its inbox works — the standing lesson from LJAAYY2's invisible-in-Real-Gamblers bug). A bot standing in the room also gives Jett a live second viewpoint: it can confirm it sees Faceless's avatar in the room and can be walked to each bot marker to confirm the marker spots are reachable and correctly placed relative to the tables. Note the known presence bug pattern: if the bot says it's in the room but isn't visible, use the two-step room-hop workaround (different room link first, then this room's link).
3. **Faceless's one-word confirmations (continuous).** "Done" per batch, plus calling out any search term that found nothing — Jett logs those to the shopping list in real time so Phase 10 can end with a buy list instead of surprises.

What Jett **cannot** do on this route: see the room live, touch the editor, or verify furniture *ownership* — screenshots + bot presence are the verification ceiling, and the script is built around that.

---

## 5. Realistic time estimate — first version

| Block | Estimate |
|---|---|
| Phase 0 — create room, name/description, calibrate | ~5 min |
| Phases 1–2 — floors/walls + entry | ~20 min |
| Phases 3–5 — blackjack + poker + RPS (the playable core) | ~25–30 min |
| **→ Playable v0.5 checkpoint (games can run here)** | **~50–60 min in** |
| Phases 6–8 — stage + radio + lounge | ~30–35 min |
| Phases 9–10 — VIP corner + polish + settings + final save | ~15 min |
| **Full v1 (all zones, corrected)** | **≈1 h 40 min – 2 h of on-phone time** |

Assumptions: items are mostly owned (fallbacks used freely), batches are followed without mid-build shopping, and screenshots come at checkpoints. Add ~30 min if several hero items (poker table, DJ booth) are missing and get substituted slowly; the stacked-platform stage (Phase 6) is the swing factor — floor-rug stage keeps it at the fast end. A second session (~45 min) for the shopping-list items and the stacked VIP platform turns v1 into the full DESIGN.md layout. The bots' relaunch + station check is separate (~10 min with Faceless present, per the standing relaunch plan) and can happen right after the v0.5 checkpoint — the room doesn't need to be finished for the games to run in it.

---

## Sources (support.highrise.game, fetched 2026-11-22)

- "How Do I Design My Room and Add More Furniture?" — https://support.highrise.game/en/articles/8043385-how-do-i-design-my-room-and-add-more-furniture — pencil icon to enter design mode; bottom menu of owned furniture; filter icons next to "All"; search owned items by name; drag-and-drop placement; Item Menu axis switching (vertical/horizontal) and Change State; **Save** icon top-right, **Exit** (left) discards changes, **Undo** reverses the last tweak.
- "How do I create a new Room?" — https://support.highrise.game/en/articles/8043381-how-do-i-create-a-new-room — Profile → Creations → Create a Room; pick size/style/description; **room size cannot be changed once created**.
- "How do I decorate my Room?" — http://support.highrise.game/en/articles/17758972-how-do-i-decorate-my-room (updated 2026-11-03) — design mode place/move/rotate, undo/redo, grouping furniture; Upgraded Rooms: layout changes, custom spawn points, lighting, pets; furniture sources (Shop, Marketplace, trades, Grabs, events); Pick Up My Furniture / Pick Up All Furniture; room thumbnail set by owner in room settings and reviewed; screenshot how-to incl. Hide Room UI on Double Tap (Settings → Accessibility).
- "How do I add moderators and designers to my Room?" — http://support.highrise.game/en/articles/17758988-how-do-i-add-moderators-and-designers-to-my-room (updated 2026-11-03) — designers can enter design mode and place/move/remove furniture, including building simultaneously; up to 50 designers / 50 moderators in a regular Room; designer-placed furniture stays the designer's property; designers and moderators can always enter, even when the room is full.
- "How do I change who can enter my Room?" — http://support.highrise.game/en/articles/17758991-how-do-i-change-who-can-enter-my-room — Edit Room via info panel → room name → Edit Room (or My Creations in the Directory); Access options Everyone / Friends / Followers / My crew / Only me.

Design source: `~/workspace/highrise-bot/world-building/DESIGN.md`. Bot-state facts (bots down since Nov 2, tokens not stored, verify-by-whisper rule, presence-bug workaround) are from the project's standing records in `~/MEMORY.md` / the parent conversation summary, not from the support articles.
