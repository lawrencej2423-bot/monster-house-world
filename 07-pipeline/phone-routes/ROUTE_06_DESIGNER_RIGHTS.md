# Phone Route 6 — Designer-Rights Delegation Inside the Highrise App

Question: can a room owner grant design/decorate rights to another account, can a bot
account or a second user account hold those rights and actually edit the room, and is
there any non-phone client for the main Highrise app that could run in a cloud/browser
environment? Researched 2026-11-22 from support.highrise.game, create.highrise.game,
the official Steam store page, and the Bot SDK installed in this workspace. No logins
were made and no credentials were handled.

## 1. Yes — owners can grant designer rights to other accounts

Per the official Help Center ("How do I add moderators and designers to my Room?",
updated 2026-11-03):

- "Room owners can give other players two roles: designers help build the room, and
  moderators help keep it safe. You add either one from your room settings."
- "Designers can enter design mode and place, move, and remove furniture in your
  room, including building alongside you at the same time."
- A regular Room can have **up to 50 moderators and up to 50 designers**. Moderators
  and designers can always enter the room, even when it is full.
- Roles are removed the same way (tap the player in the list → Remove Designer /
  Remove Moderator); the room's info panel lists everyone under
  **Moderators & Designers**.

Ownership caveat (Help Center, "How do I collaborate with others when designing my
Room?" and "How do I decorate my Room?"): furniture always belongs to whoever placed
it. A designer decorating with their own inventory keeps ownership of those pieces —
if the designer removes them (or the room is deleted), the pieces return to the
designer's inventory. Anyone with Design Rights can move furniture around, but no
one can take anyone else's items. So a delegated builder decorating with *their*
furniture leaves the room dependent on their account; decorating with the *owner's*
furniture requires being logged in as the owner.

Crew Rooms are a separate case: Crew Leaders and members whose role has
**Manage crew rooms** can decorate and moderate the Crew Room.

## 2. Can a bot account (LJAAYYBot / LJAAYY2) hold designer rights and edit?

**Hold the rights: yes — in fact bots require them.** The official bot guide on
create.highrise.game states: "Bots need designer rights to the room they're
entering." The Bot SDK docs say the same: a bot can enter a room it doesn't own only
if it has designer rights there, or if the owner assigns the bot to the room
(Creator Dashboard → Creations → Three Dots → **Assign Bot**). The SDK also exposes
`get_room_privilege` / `change_room_privilege`, and its RoomPermissions model has a
`designer` flag — designer privilege is a real, grantable property of a bot user.

**Edit the room: no — not through the bot API.** For a bot, "designer rights" are an
*entry* privilege, not a building capability. The Bot SDK's complete method list
(verified against SDK 25.1.0 installed in `~/workspace/highrise-bot/`) covers chat,
whispers, emotes, reactions, walking/teleporting, outfits, inventory *queries*,
wallet/tips, voice, moderation, and room-privilege changes. There is **no
design-mode, furniture-placement, or room-layout method of any kind** — the only
"furniture" string in the SDK is an inventory category label in the Web API models.
Design mode exists only inside the game client UI (tap the pencil icon, drag and
drop; Help Center "How do I design my Room and Add More Furniture?" /
"How do I decorate my Room?").

Could a bot account instead be signed into the game client and driven through
design mode like a player? No source supports this: bot accounts are created on the
creator portal purely as API-token identities, and no Highrise doc describes signing
a bot user into the phone or Steam client. Treat as **not a documented route**
(unverified, presumed unavailable) rather than a proven impossibility.

## 3. Can a second user account hold designer rights and edit?

**Yes.** Any ordinary player account the owner adds as a designer gets full design
mode in that room: place, move, rotate, and remove furniture, change layout/lighting/
spawn on upgraded rooms, with undo/redo and simultaneous building alongside the
owner (Help Center, "How do I decorate my Room?").

The catch for agent-building: the editing is **manual, inside the game client**.
There is no API, web editor, or file format for room decoration — an agent could
only "do it" by driving a logged-in game client UI (e.g. GUI automation), with a
human supplying the sign-in. The account doing the editing must be signed in on a
real client (next section), and furniture placed comes from *that* account's
inventory (see the ownership caveat in §1).

## 4. Non-phone clients for the main Highrise app

Official clients for the main game (one account works everywhere — avatar,
inventory, and friends carry across phone, PC, and Mac per the Steam page):

| Client | Platform | Source |
|---|---|---|
| Phone app | iOS (App Store), Android (Google Play) | highrise.game / support |
| Tablet | iPad; Mac App Store version on Apple-silicon Macs | App Store listing via lifesim roundup |
| **Steam client** | **Windows and macOS** — "Highrise: Avatar & Social World," free-to-play, released **Oct 22, 2025** by Pocket Worlds | store.steampowered.com/app/3474800 |
| Web / browser version | **None found.** No official browser client; the official site lists only App Store, Google Play, Steam, macOS, Windows | lifesim.com roundup of official listings (secondary source) |

Steam minimum requirements (official store page): Windows 7+ x64 (Steam itself
requires Windows 10+), 4 GB RAM, DX10 graphics card, 1 GB storage; macOS 11
(Big Sur)+, 4 GB RAM, 1 GB storage.

**Cloud implication:** the Steam client is a native Windows/Mac app, not a web
page — it cannot run in a browser tab by itself. It *could* run on a cloud Windows
VM (which would need a DX10-capable/GPU display and 4 GB+ RAM) and be viewed through
a browser-based remote desktop into that VM, with the user signing into Steam and
Highrise themselves. That is a GUI-automation route for a second "builder" account,
not an API route, and it is untested. Third-party Android emulators (BlueStacks,
MEmu) also run the phone app on a PC, but they are unofficial and equally GUI-bound.

## Verdict

Designer-rights delegation is real and generous (up to 50 designers, simultaneous
building), and a second user account holding those rights can fully decorate a
room — but only by hand, inside a logged-in game client (phone, tablet, or the
Steam PC/Mac client; there is no official web client). Bot accounts can *hold*
designer privilege — they need it just to enter — but the Bot API exposes zero
building functions, so LJAAYYBot/LJAAYY2 cannot decorate anything through the API.
Route 6 therefore helps only if paired with a driven game client (Route: cloud
Windows VM + Steam + remote desktop, user signs in); designer rights alone give
agents no way to place a single piece of furniture.

## Sources

- https://support.highrise.game/en/articles/17758988-how-do-i-add-moderators-and-designers-to-my-room (updated 2026-11-03)
- https://support.highrise.game/en/articles/8043404-how-do-i-collaborate-with-others-when-designing-my-room
- http://support.highrise.game/en/articles/17758972-how-do-i-decorate-my-room (updated 2026-11-03)
- https://support.highrise.game/en/articles/8043385-how-do-i-design-my-room-and-add-more-furniture
- http://support.highrise.game/en/articles/17758991-how-do-i-change-who-can-enter-my-room
- https://dev3-create.highrise.game/learn/bots/guides/creating-a-bot ("Bots need designer rights to the room they're entering")
- https://pypi.org/project/highrise-bot-sdk/ (SDK docs + changelog: privilege methods, no furniture methods)
- Local check: Bot SDK 25.1.0 in ~/workspace/highrise-bot/imported/bot-package/.venv — full method list grepped; only "furniture" hit is an inventory category in models_webapi.py
- https://store.steampowered.com/app/3474800/Highrise/ (Steam client, Windows/macOS, system requirements, "same account everywhere")
- https://lifesim.com/blog/highrise-game (secondary roundup: no official browser version; official listings are App Store / Google Play / Steam / macOS / Windows)
