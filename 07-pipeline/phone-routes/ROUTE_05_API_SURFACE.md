# ROUTE 05 — API Surface: What Can the Highrise APIs Actually Change About Rooms/Worlds?

Checked: 2026-11-22. Sources: official docs at create.highrise.game (Web API + Bots sections),
the official Python Bot SDK installed locally (highrise-bot-sdk **25.1.0**, `models.py` /
`webapi.py` — the SDK's request classes mirror the documented Bot API endpoints 1:1), and the
PyPI SDK changelog. No tokens used, no live credentialed API calls made.

## Verdict up front

| Capability asked about | Any documented API? |
|---|---|
| Create a room or world | **NO** — no endpoint in either API |
| Place / move / remove furniture or objects in a room | **NO** — no endpoint in either API |
| Change room scenery (walls, floors, layout, name, description, thumbnail) | **NO** — no write endpoint; room fields are read-only output |
| Grant designer rights | **YES — one narrow exception:** the **Bot API** can grant/revoke designer (and moderator) privilege *for the room the bot is currently in* (`ChangeRoomPrivilegeRequest` / `set_room_privilege`). It grants a *person* editing rights; it does not itself edit anything. See §3. |

An agent-side API route to *building* therefore does **not** exist. The APIs can read rooms,
run a bot's avatar inside an existing room, moderate it, buy room boost/voice time — and hand a
human (or another account) designer rights in that room. The actual placing of furniture remains
an in-client / Highrise Studio act.

---

## 1. Web API (REST, base `https://webapi.highrise.game/`)

Official overview states the API is public, needs no auth, and — in its own words —
**"any data modification or updating is unsupported."**
Source: https://create.highrise.game/learn/web-api/general/overview

The overview lists exactly five resources: **Users, Rooms, Posts, Items, Grabs.**
Every documented endpoint is a `GET`. There are no POST/PUT/PATCH/DELETE endpoints anywhere in
the Web API docs. Endpoint by endpoint:

| Endpoint | Method | What it does | Build-relevant? |
|---|---|---|---|
| `/users` | GET | List users (filter by username) | No — read only |
| `/users/{user_id}` | GET | One user's profile/outfit/follower counts | No — read only |
| `/rooms` | GET | List rooms; filters: `owner_id`, `room_name`, `limit`, `sort_order`, cursors | No — read only |
| `/rooms/{room_id}` | GET | One room's metadata | No — read only (see note) |
| `/posts` | GET | List newsfeed posts | No |
| `/posts/{post_id}` | GET | One post | No |
| `/items` | GET | List catalog items (note on the page: "This endpoint does not return emotes") | No — item *catalog data*, not room placement |
| `/items/{item_id}` | GET | One catalog item | No |
| `/grabs` | GET | List grabs (gacha/reward pools) | No |
| `/grabs/{grab_id}` | GET | One grab | No |

Note on `GET /rooms/{room_id}`: the response *contains* fields like `disp_name`, `description`,
`access_policy`, `category`, `designer_ids`, `moderator_ids`, `thumbnail_url`, `banner_url` —
but they are output-only. There is no corresponding write endpoint to set any of them, so a room's
name, description, access policy, designer list, and scenery cannot be changed through the Web API.

Doc URLs:
- Overview: https://create.highrise.game/learn/web-api/general/overview
- Get Rooms: https://create.highrise.game/learn/web-api/endpoints/invoke_get_rooms
- Get Room: https://create.highrise.game/learn/web-api/endpoints/invoke_get_room
- Get User: https://create.highrise.game/learn/web-api/endpoints/invoke_get_user
- Get Items: https://create.highrise.game/learn/web-api/endpoints/invoke_get_items
- Get Item: https://create.highrise.game/learn/web-api/endpoints/invoke_get_item
- Get Posts: https://create.highrise.game/learn/web-api/endpoints/invoke_get_posts
- Get Post: https://create.highrise.game/learn/web-api/endpoints/invoke_get_post
- Get Grab: https://create.highrise.game/learn/web-api/endpoints/invoke_get_grab

## 2. Bot API (WebSocket, via the official Python SDK) — full request surface

Every request class in SDK 25.1.0 `highrise/models.py`, grouped. This is the complete documented
Bot API surface; if a capability is not here, it is not in the Bot API.

**Chat / messaging (no room-state change):**
`ChatRequest`, `IndicatorRequest`, `ChannelRequest`, `EmoteRequest`, `ReactionRequest`,
`SendMessageRequest`, `SendBulkMessageRequest`, `GetConversationsRequest`, `GetMessagesRequest`,
`LeaveConversationRequest`, `MessageMediaRequest`, `KeepaliveRequest`.

**Avatar movement — moves AVATARS, never objects:**
- `TeleportRequest` — teleport a *user* to a position.
- `FloorHitRequest` — "Move the bot to the given destination" (the bot's own walk).
- `AnchorHitRequest` — move the bot onto a furniture *anchor* (i.e., sit on existing furniture).
  The furniture must already exist in the room; this consumes an anchor, it does not create one.
- `MoveUserToRoomRequest` — move a user to a *different existing room* (requires bot operator to
  own the target room or hold designer rights there).

**Room reads:** `GetRoomUsersRequest` (occupants + positions), `SessionMetadata` (includes
`room_info`: owner_id, room_name — read-only).

**Moderation & privileges:**
- `ModerateRoomRequest` — kick / ban / unban / mute a user.
- `GetRoomPrivilegeRequest` — read a user's `RoomPermissions`.
- `ChangeRoomPrivilegeRequest` — **see §3.**

**Voice:** `CheckVoiceChatRequest`, `InviteSpeakerRequest`, `RemoveSpeakerRequest`,
`BuyVoiceTimeRequest` (buys voice time for the current room).

**Money / items — affect wallets and the bot's own avatar, not the room:**
`GetWalletRequest`, `TipUserRequest`, `BuyRoomBoostRequest` (buys/applies a room *boost* token to
the current room — a visibility/traffic effect, not scenery), `GetInventoryRequest`,
`GetBackpackRequest`, `ChangeBackpackRequest` (the bot's outfit items), `GetUserOutfitRequest`,
`SetOutfitRequest` (the bot's own outfit), `BuyItemRequest` (buys a catalog item for the bot's
inventory — does not place it in a room).

**Events a bot can receive:** Chat, Emote, Reaction, UserJoined, UserLeft, Channel, TipReaction,
UserMoved, Voice, Message, RoomModerated. None reports or carries furniture/scene changes.

**Negative-search evidence:** grepping the full SDK source (`models.py`, `models_control.py`,
`models_webapi.py`, `webapi.py`, `__init__.py`) for `furniture`, `place`, `create_room`,
`scenery`, `wallpaper`, `flooring`, `spawn` returns only: (a) `LegacyRewardCategory.FURNITURE =
"furniture"` in `models_webapi.py` — a *reward/gacha category label* in Web API data, not a
placement function; and (b) a control-protocol comment "A room instance has been spawned" —
server-side instance lifecycle, not callable by bots. There is no create-room, create-world,
place-item, move-object, or set-scenery request anywhere in the SDK.

The SDK also embeds the Web API as `self.webapi` with only getters — `get_user`, `get_users`,
`get_room`, `get_rooms`, `get_post`, `get_posts`, `get_item`, `get_items`, `get_grab`,
`get_grabs` (`highrise/webapi.py`) — matching §1 exactly: all reads, zero writes.

Doc URLs:
- Bot API endpoint docs pattern: https://create.highrise.game/learn/bots/api/endpoints/chatrequest ,
  https://create.highrise.game/learn/bots/api/endpoints/teleportrequest
- SDK (official): https://pypi.org/project/highrise-bot-sdk/ (changelog records each method as added)

## 3. The one exception: granting designer rights (Bot API)

`ChangeRoomPrivilegeRequest` — SDK method `self.highrise.set_room_privilege(user_id, privilege)`
(added in SDK 23.1.0b5, 2023-04-11). Official doc text, verbatim:

> "Change the room privileges for provided `user_id`. This can be used to both give and take
> moderation and designer privileges for current room. Bots have to be in the room to change
> privileges. Bots are using their owner's privileges."

The payload is `RoomPermissions { moderator: bool, designer: bool }`, so a bot **can** set
`designer: true` for a user in the room it is currently connected to — provided the bot's owner
holds sufficient privilege in that room (the bot acts with the owner's privileges; a bot cannot
manufacture rights its owner doesn't have, and it can only affect the *current* room).

Doc URL: https://create.highrise.game/learn/bots/api/endpoints/changeroomprivilegerequest

**What this does and doesn't do:** it can hand designer rights to the user (or another account)
so that account can then decorate *manually in the app*. It does not let the bot place a single
item, and there is no documented way for the bot to exercise designer rights itself — designer
mode (the in-app room editor) has no API counterpart.

## 4. Bottom line for the phone-route search

- No documented API — Web or Bot — can create a room/world, place/move furniture or objects, or
  alter scenery. The Web API is explicitly read-only ("any data modification or updating is
  unsupported"); the Bot API's writes are limited to chat, avatar movement, moderation,
  voice/boost purchases, the bot's own outfit/inventory, tips — and room privileges.
- The single building-adjacent API power is **granting designer rights in the current room** via
  a bot (`set_room_privilege`). Useful as a setup step (e.g., a bot grants the owner's alt
  designer rights), but the decorating itself still has to happen in the Highrise client or
  Highrise Studio.
- Conclusion: **an agent-side API route to building does not exist.** Any "agent builds the
  world" path must go through the client/Studio UI (other routes in this series), not the APIs.
