# ROUTE 07 — Jett on Faceless's Paired iPhone

**Device:** iPhone 12 Pro Max (device_id `85556b6e-8c13-4835-8fe0-43527bf0597c`), platform iOS, device family iPhone13,4, Muse app version 16.2.0. Connection state at check time (2026-11-22 ~12:42 PST): **online**.
**Method:** `device.describe` only (read-only). No command was invoked; nothing on the phone was changed.
**Docs check:** `~/docs/devices/` has **no iPhone guide** — its files are `charm.md`, `gadget.md`, `glasses.md`, `home_link.md`, `mac_app.md`, `quest.md`, `tailscale.md` (plus a `home_link/` folder). Nothing in `~/docs/muse.md` describes iPhone app control either.

## Verdict

**There is NO command that opens arbitrary apps, taps, swipes, types into other apps, or controls the Highrise app. This route cannot build or edit a Highrise world/room.**

`device.describe` returned 66 commands. Every one of them is either (a) a data read/write through an iOS system framework (calendar, contacts, reminders, health, location), (b) an action inside the Muse app itself (alarms, timers, message draft cards, invite/subscription sheets), or (c) a scoped media/device API for one specific Apple service (Apple Music via MusicKit, HomeKit accessories). None of them is a UI-automation, screen-control, or "open app X and operate it" capability. iOS gives third-party apps no such control over other apps, and the paired-device command set reflects that.

## The closest things to "controlling another app" — and why none reaches Highrise

| Command | What it actually does | Why it doesn't help with Highrise |
|---|---|---|
| `music.player.play` / `music.player.control` / `music.player.queue` / `music.player.settings` | Starts/controls playback in the **Apple Music app** via MusicKit (play, pause, queue, shuffle/repeat) | Media API for Apple Music only; no UI taps, no other app |
| `music.library.*`, `music.playlists.*`, `music.catalog.*`, `music.favorites.*`, `music.ratings.set`, `music.albums.get`, `music.artists.get`, `music.recently_played`, `music.recommendations`, `music.status` | Reads/edits the Apple Music library, playlists, favorites, ratings | Apple Music data only |
| `home.accessory.set`, `home.scene.run`, `home.choreograph`, `home.scene.synthesize`, `home.bind_geofence` | Writes characteristics to **HomeKit** accessories / runs HomeKit scenes | Smart-home devices, not phone apps |
| `message.draft` | Creates a message **draft card in the Muse chat** (body + recipients); returns `draft_presented`. It does not open the Messages app, type into it, or send | Draft stays in Muse until the user acts |
| `device.find` | Returns a `metaai://find-my[...]` deep link **for the user to tap** to locate his smart glasses | Jett supplies a link; the user does the tapping. Glasses only |
| `invite.upsell` | Opens the invite-sharing sheet (Muse app) | Muse app UI only |
| `subscriptions.upgrade` | Launches the Meta AI subscription upgrade flow | Muse/Meta AI flow only |

## Everything else is data or Muse-app-internal

- **Alarms/timers (Muse app's own):** `alarm.set`, `alarm.list`, `alarm.update`, `alarm.dismiss`, `alarm.dismiss_all`, `timer.set`, `timer.list`, `timer.cancel` — alarms/timers run inside Muse; even the user's own Clock-app alarms/timers are explicitly invisible to these.
- **Calendar (EventKit):** `calendar.search`, `calendar.events.create`, `calendar.events.update`, `calendar.events.delete`.
- **Contacts (Apple Contacts):** `contacts.search`, `contacts.create`, `contacts.update`, `contacts.delete` — writes go direct to Contacts; the description itself notes "it does not open the Contacts app."
- **Reminders:** `reminders.list`, `reminders.create`, `reminders.update`, `reminders.delete`, `reminders.complete`.
- **Location/geofences:** `location.get`, `location.set_sharing_mode`, `geofence.set`, `geofence.list`, `geofence.remove`.
- **Health:** `health.backfill` (one-time historical Health sync request).
- **Bluetooth:** `bluetooth.scan` (BLE advertisement scan only).
- **HomeKit reads:** `home.list`, `home.accessories.list`, `home.accessory.get`, `home.scene.list`, `home.bridge.list`, `home.bridge.remove`, `home.security.sweep`.

**Data sources on the device:** calendar, contacts, health, location, reminders (all emit proactively; at check time none of the five showed permission granted in the describe output). Enabled permissions listed: bluetooth, notifications_post, photos.

## Bottom line for the world-build

The paired iPhone gives Jett **zero hands inside the Highrise app**: no launching it, no tapping the room editor, no dragging furniture, no typing. Anything Highrise-on-phone remains 100% manual by Faceless himself, with Jett at most talking him through taps live or handing him links/text to paste. Any route that needs Jett to "do it through the phone" has to come from somewhere other than this device's command set.
