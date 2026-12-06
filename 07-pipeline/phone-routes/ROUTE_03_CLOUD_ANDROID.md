# PHONE ROUTE 3 — Cloud Android Phones Running the Highrise App

Investigated 2026-11-22. Question: can an agent get a cloud Android phone, install the
Highrise app on it, and drive it (touch / ADB / script) to build Faceless's space —
without any physical phone or computer?

## The distinction that decides everything (read first)

- **Rooms** are decorated **inside the Highrise phone app** — tap the pencil icon in a
  room you own / have design rights in, drag furniture from your own inventory, save.
  This is the ONLY thing any phone route can build.
- **Worlds** are **not** built on a phone at all. Per Highrise's own Help Center,
  Worlds are "uniquely crafted by creators using Highrise Studio" — a Unity-based
  desktop tool with 3D modeling and Lua scripting, published through the Creator
  Portal. The phone app can only *enter and play* a World, never create one.

**So this route's ceiling is: a decorated Room, built by driving the app's room
editor with taps/drags. It cannot produce a Studio World, its Lua gameplay, or its
custom assets — no matter which cloud phone service is used.**

Sources: support.highrise.game "Highrise Worlds" article; highrise.game Studio
glossary ("Room: player term for social/decorated spaces inside the app. World: a
Studio-built 3D experience published through Highrise Studio").

## Services compared

### 1. Redfinger (cloudemulator.net) — the gaming cloud phone ⭐ best fit in this class

- **What it is:** A persistent cloud Android phone (ARM virtualization) built for
  24/7 gaming/AFK use, not for QA. Servers in US, Taiwan, Singapore.
- **Arbitrary app installs:** YES — this is its core model. Google Play Store is
  pre-installed; you open Play, search, and install like a normal phone (its own
  how-to walks through exactly this). File upload and batch installation are also
  built-in tools. Highrise is a normal Play Store app, so the install path exists.
- **Control an agent can drive:** Web browser access (no install), Windows client,
  and Android/iOS controller apps — i.e. a streamed screen with touch, operable
  through a browser session. Redfinger's business pages also advertise ADB access
  and an API for automation/enterprise, plus "support for automation scripts" —
  meaning scripted taps (ADB input / uiautomator-style) are plausible on paid tiers,
  though the consumer tiers are sold as manual-control-first and the ADB/API detail
  is thin in public docs (verify on the actual plan before relying on it).
- **Persistence:** YES — the strongest point. The phone keeps running 24/7 after you
  close the controller app; apps, accounts, and data stay on *your* rented device
  across sessions for as long as the plan is paid. A room build can be done across
  many sittings.
- **Pricing:** Tiered per phone (VIP/KVIP/SVIP/XVIP, 4–16 GB RAM, Android
  8.1/10/12/15). Official per-tier prices sit behind the purchase flow; third-party
  2026 reviews put a single phone at roughly **$9/mo entry, ~$15–25/mo standard,
  ~$30+/mo higher tiers**. A 6-hour free trial is offered. Treat exact dollars as
  unverified until seen in the purchase screen.
- **Risks:** Specs/pricing are not fully transparent; UI language defaults can be
  rough; it is a gaming product, so support for "an AI is dragging furniture" is
  nil — if the streamed touch precision is poor, fine placement in the room editor
  will be slow and fiddly. Highrise account sign-in inside the cloud phone is
  Faceless's own login — nobody else should ever type it.

### 2. Genymotion Cloud (SaaS / PaaS) — the scriptable emulator

- **What it is:** Developer-grade cloud Android virtual devices, run in the browser
  or inside your own AWS/GCP/Azure/Alibaba account (PaaS device images).
- **Arbitrary app installs:** PARTIAL. Google Play is **not pre-installed** — you add
  it via Genymotion's Google Play widget first, then sign into Play and install; or
  sideload an APK (file upload / drag-and-drop is supported). Genymotion's own help
  warns some apps/games will show "device isn't compatible" in Play, and that it is
  "a professional tool… not a gaming-focused emulator, so many games will not work
  out of the box." Highrise installing cleanly is **not guaranteed** — this must be
  tested before any money is spent (60-minute free trial exists, on request).
- **Control an agent can drive:** BEST scripting story of the five — full **ADB**
  access plus the `gmsaas` CLI ("create, control and connect your devices to ADB to
  make your own scripts"), Appium/Espresso/Detox support. An agent could in
  principle script taps/swipes via ADB once a human got Highrise installed and
  signed in.
- **Persistence:** Devices are account-held instances you create, start, and stop;
  billing is per *running* minute, so the device can sit stopped between build
  sessions. It is a testing tool, not a 24/7 always-on phone — leaving it running
  to "live" in Highrise bills continuously.
- **Pricing (official, genymotion.com):** Pay-As-You-Go **$0.06/minute per running
  device** (≈ $3.60/hour, max 2 simultaneous devices by default); Unlimited
  **$219/mo per device** ($179/mo billed annually); PaaS device image **$0.60/hour
  per instance + cloud provider fees**. A few hours of room-decorating ≈ a few
  dollars on PAYG; a multi-day build with the device left on gets expensive fast.

### 3. Samsung Remote Test Lab (RTL) — free, but the wrong shape

- **What it is:** Samsung's free lab of *real* Galaxy phones/tablets, reserved and
  driven from a browser. Requires a (free) Samsung Developer account.
- **Arbitrary app installs:** NO, not really. The documented flow is uploading and
  installing **your own app's APK** for testing ("Install APK" in the web client).
  It is a device-testing lab, not a personal phone — no documented Play Store
  personal-install flow, and sessions are shared-pool hardware.
- **Control an agent can drive:** Browser-only streaming with mouse/touch; third-
  party analyses are explicit that RTL provides **no API access** and no SSH/ADB
  over the network out of the box — "the only way to automate is to record user
  actions and play them back." Not agent-scriptable in any serious way.
- **Persistence:** NONE usable. Free credits: **20 credits/day = 5 hours/day max**,
  30-minute minimum reservations, then you re-queue. Devices are a shared pool —
  you do not get "your" phone back, and leftover state from other testers is a
  known quirk. A multi-session room build with a signed-in personal Highrise
  account does not fit this at all (and signing a personal account into shared
  lab hardware is a bad idea regardless).
- **Pricing:** **$0** — the only free option here, and still not viable for this job.
- **Verdict:** Useful to *check* how an app behaves on a Galaxy for 30 minutes.
  Not a build route.

### 4. BrowserStack App Live — real devices, wiped after every session

- **What it is:** The big real-device QA cloud (30,000+ real devices) streamed into
  a browser, for manually testing *your* app.
- **Arbitrary app installs:** YES within a session — App Live explicitly supports
  installing apps via the Play Store (some device models excluded), alongside its
  main upload-an-APK flow.
- **Control an agent can drive:** Web-based touch/gestures in session; App Automate
  (Appium etc.) exists for scripted runs of uploaded apps; BrowserStack also ships
  an MCP server that lets agents launch apps on real devices. In principle an
  agent could drive the streamed session — but see persistence.
- **Persistence:** **ZERO by design.** BrowserStack's own security policy: every
  physical device is "restored to its factory settings after each testing session,"
  all data destroyed; every session starts pristine. The Highrise sign-in, the app,
  and any in-progress room state on the device vanish when the session ends.
  (Room *designs* save server-side to the Highrise account when you hit Save in
  the editor — so work saved before session-end isn't lost — but every new session
  means reinstall + full re-login, and nothing can be left running.)
  Persistence is only available via the Enterprise "Custom Device Lab" (cleanup
  can be disabled on dedicated devices) at custom pricing.
- **Pricing:** App Live Individual **$39/mo** (annual) / Freelancer 100-minute plan
  ~$12.50–19/mo; Team from $150/mo. Priced as a QA tool, because it is one.
- **Verdict:** Wrong tool: built to test apps in disposable sessions, priced per
  tester seat, and it actively wipes the one thing this job needs — a phone that
  stays signed in.

### 5. LambdaTest (now TestMu AI) — same QA shape as BrowserStack

- **What it is:** Real-device + emulator testing cloud (10,000+ real devices),
  rebranded TestMu AI in Jan 2026; same product underneath.
- **Arbitrary app installs:** Its model is **upload your app binary** (APK upload
  API for real devices) and run manual/automated test sessions. It is not sold as
  a phone you browse Play on; arbitrary Play Store installs are not its documented
  flow.
- **Control an agent can drive:** Appium/Espresso/Maestro automation and manual
  live sessions in browser — scriptable for *tests of your own app*, not for
  babysitting a third-party game through hours of furniture placement.
- **Persistence:** Test-session model like BrowserStack — devices are a shared
  pool handed out per session; no "your phone, always on, still signed in"
  offering on standard plans. Free tier real-device sessions are capped at
  ~1–2 minutes each, 5 uses — enough to see the model, not to build anything.
- **Pricing:** Real-device manual (Real Devices Plus) **~$39/mo** per parallel
  (annual billing); native app automation **$159/mo per parallel**. Per-parallel
  QA pricing, again.
- **Verdict:** Same mismatch as BrowserStack, with less Play-Store support. Skip.

### Also in the class: cloud-phone farms (LDCloud, VSPhone, GeeLark, etc.)

Same family as Redfinger — rented persistent Android phones aimed at gaming and
multi-account use, Play Store installs, web/app control, roughly $5–30/mo per
phone depending on tier. They inherit Redfinger's verdict (can hold a signed-in
Highrise and build a Room over multiple sessions) and its risks (opaque pricing,
consumer-grade support). No separate deep-dive done; Redfinger is the best-
documented representative.

## Head-to-head

| Service | Play install of Highrise | Agent-drivable control | Session persistence | Price (entry) | Fit |
|---|---|---|---|---|---|
| **Redfinger** | ✅ Play pre-installed | Web touch; ADB/API advertised (paid/enterprise) | ✅ 24/7, your device, stays signed in | ~$9/mo (3rd-party est.) + 6h trial | **Only real fit** |
| Genymotion Cloud | ⚠️ Add Play widget; compatibility not guaranteed | ✅ ADB + gmsaas CLI, best scripting | ⚠️ Device persists stopped; bills while running | $0.06/min PAYG | Test-first backup |
| Samsung RTL | ❌ Own-APK testing only | ❌ Browser only, no API | ❌ 30-min–5h/day shared pool | Free | Not viable |
| BrowserStack App Live | ✅ Play installs in-session | Web touch; Appium; MCP for app launch | ❌ Factory-wiped after every session | $39/mo | Wrong tool |
| LambdaTest / TestMu | ❌ Upload-your-APK model | Appium etc. for own-app tests | ❌ Shared-pool sessions | ~$39/mo real-device | Wrong tool |

## Bottom line for this route

1. **What it can produce:** a **Room** — Faceless's room decorated in the in-app
   editor (furniture from his own inventory, placed by taps/drags, saved to his
   account). **What it can never produce:** a Studio **World** — those are built
   only in Highrise Studio (Unity) on desktop and published via the Creator
   Portal. Any plan that says "build the world through a phone" is really
   "decorate a room through a phone."
2. **Only one service class fits:** the persistent gaming cloud phones
   (Redfinger and its farm-class peers). They alone combine Play Store installs,
   a phone that stays on and stays signed in between sessions, and browser-based
   touch an agent could drive. The QA clouds (BrowserStack, LambdaTest, Samsung
   RTL) are architecturally opposed to the job — disposable, wiped, shared-pool
   test sessions. Genymotion sits between: genuinely scriptable via ADB, but
   Highrise may refuse the virtual device, and per-minute billing punishes the
   long, slow work of decorating.
3. **Honest friction even on the best fit:** streamed-touch furniture placement
   is the fiddliest part of the Highrise editor (drag, rotate, axis moves);
   expect it to be slow going, session by session, with Faceless doing his own
   sign-in on the cloud phone. Nothing here was signed up for, and no pricing
   should be quoted to Faceless beyond the ranges above without checking the
   live purchase screen first.

## Sources

- Genymotion Cloud product + pricing (ADB/gmsaas, APK sideload, $0.06/min PAYG,
  $219/mo Unlimited, Play widget note): https://www.genymotion.com/product-cloud/?utm_source=direct&utm_medium=rozz-geo&utm_content=genymotion-in-the-cloud&rz=e71696832928c563
- Genymotion PaaS pricing ($0.60/hr + provider fees) and free-trial minutes:
  https://rozz.genymotion.com/qna/how-can-i-install-free-fire-on-genymotion.html
- Redfinger — Play Store installs, 24/7 running, tiers, web/Windows/app control:
  https://play.google.com/store/apps/details?id=com.redfinger.global&referrer=utm_source%3Dappbrain%26utm_medium%3Dappbrain_web%26utm_campaign%3Dappbrain_web
- Redfinger 2026 review — pricing ranges, tiers/RAM, persistence, Play installs:
  https://gologin.com/blog/redfinger-android-cloud-review/
- Redfinger business pages — ADB, API access, automation scripts, Play pre-installed:
  https://www.cloudemulator.net/redfinger-cases/use-case/virtual-android-for-global-brand-management
  and https://www.cloudemulator.net/blog/mobile-work-android.htm
- Samsung RTL — free, 20 credits/day (5 hrs), real devices, install/run apps:
  https://www.itechguides.com/products/samsung-remote-test-lab/review/
  and https://www.sammobile.com/news/galaxy-z-fold-flip-4-get-higher-quality-third-party-apps/
- Samsung RTL — 30-min sessions, browser-only, no ADB/API automation:
  https://github.com/agents-io/pokeclaw/blob/HEAD/docs/OEM_COVERAGE_TIERS.md
- BrowserStack security policy — devices factory-restored after each session:
  https://www.browserstack.com/policy/security?utm_campaign=Search-Brand-India&utm_campaigncode=Automate%209061665&utm_content=609922405116&utm_medium=cpc&utm_platform=paidads&utm_source=google&utm_term=e%20browserstack%20automate
- BrowserStack App Live — Play Store installs supported, session data cleaned:
  https://www.browserstack.com/docs/app-live/app-source/play-store
- BrowserStack App Live pricing (Individual $39/mo etc.):
  https://geekflare.com/guides/best-mobile-testing-tools/
- LambdaTest/TestMu pricing — Real Devices Plus $39/mo, native automation $159/mo,
  free real-device sessions ~1–2 min × 5:
  https://www.devicelab.dev/blog/lambdatest-app-automation-pricing-2025
  and https://www.aiignitions.com/lambdatest-review
- Highrise Worlds are Studio-built (Help Center):
  https://support.highrise.game/en/articles/9268957-highrise-worlds
- Room vs World definitions (Highrise Studio glossary):
  https://highrise.game/blog/highrise-studio-unity-lua-beginner-tutorial-glossary
