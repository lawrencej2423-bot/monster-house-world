# Phone Route 1 — Cloud Windows (Shadow PC) Streamed TO the Phone

**Question:** Faceless has no Mac/PC in the loop — everything must be controllable from his **iPhone 12 Pro Max**. Prior crew (`ROUTE_CLOUD_WINDOWS.md`) established Shadow PC Neo ($37.99/mo, RTX-class GPU, full Windows 11, browser client at pc.shadow.tech) as a real cloud Windows machine that can run Highrise Studio Hub + Unity 2022.3.30f1. This route asks the narrower question: **can he run that whole thing from the phone itself** — Shadow's iOS app / mobile browser, signing into Studio Hub/Unity/Highrise through the phone-streamed desktop, and answering Unity dialogs by touch?

**Verdict: ✅ YES for everything Faceless personally has to do — with one firm condition.** The Shadow **iOS app** (not the mobile browser — see §2) streams the full Windows desktop to his iPhone, and every step that is his alone — creating the account, signing into Unity Hub and Highrise, answering Unity permission dialogs, pressing Play, Upload, and Publish — is a tap-or-type task that works by touch. **What does NOT work by pure touch is the detailed editor building itself** (dragging objects in Unity's 3D view, gizmo work, typing Lua) — but in this project's division of labor that was never his job: the on-machine AI agent (Highrise's official path) and Jett's synced files do the building; Faceless supervises from the phone. Optional Bluetooth mouse + keyboard paired to the iPhone removes most of the remaining pain if he ever wants hands-on time in the editor.

Researched 2026-11-22. No signups, no payments, no credentials handled.

---

## 1. The phone as the terminal — what the hardware/network actually give him

- **The phone is only a screen + input.** All processing (Unity, the GPU, the 3D rendering) happens on Shadow's RTX machine; the iPhone 12 Pro Max just decodes the video stream. Its A14 chip and 6.7″ 2778×1284 display are far more than the client needs.
- **The display problem is size, not resolution.** Streamed at native resolution, a full Unity editor (Scene view + Hierarchy + Inspector + Project panels) on a 6.7″ screen is microscopic. Mitigations, all built in:
  - Shadow **auto-detects the client display and scales the stream**; automatic resolution works in the iOS app, and a **custom lower resolution** (e.g. ~1600×900 or 1280×720 in landscape) can be set via Windows settings/NVIDIA panel on the Shadow PC.
  - **Windows display scaling at 150–200%** on the Shadow PC makes buttons and dialog text finger-sized. Trade-off: less visible workspace — acceptable when his tasks are dialogs, sign-ins, and pressing Play/Upload, not layout work.
  - Work in **landscape**, always.
- **Network is the real requirement.** Shadow's own guidance: **15 Mb/s floor**, 30+ Mb/s for higher resolutions, ~50 Mb/s comfortable at 1080p; **5 GHz Wi-Fi preferred** (Ethernet impossible on a phone), latency ideally under ~30 ms for gaming-grade feel. For this use — sign-ins, dialogs, watching play-tests — the tolerance is looser: a stable 5 GHz Wi-Fi or strong 5G connection at home is enough; a weak cellular signal will make the stream stutter and taps feel laggy, which makes dialog duty frustrating but not impossible. Unity/Studio downloads happen **inside** the datacenter at up to 1 Gb/s, so his phone connection never carries the big files.
- **Session limits are not a blocker:** Neo allows ~210 hrs/month, sessions run for hours with instant reconnect, and the PC idles off after ~30 min — build sessions supervised from the phone fit comfortably.

## 2. Which client on the phone: the iOS app ✅ — mobile browser ❌

- **Use the native Shadow PC iOS app** (App Store, seller BLADE/Shadow; requires iOS 15.0+; iPhone supported). It is the client Shadow builds for this: it supports **peripherals (mouse, keyboard, controller, display)**, native-resolution auto-scaling, a **"Touch" mouse mode** (tap = click, drag = mouse move, with an option to disable its special gestures), a built-in **virtual touch controller**, and **Companion mode** (phone as trackpad + full keyboard for a session). Signing in to the app itself is his Shadow account, in the app's own native login screen — big, phone-friendly fields.
- **Do NOT plan on pc.shadow.tech in iPhone Safari/Chrome.** Shadow's browser access is built for **Chromium-based browsers with H.264**; every browser on iOS is WebKit underneath (including Chrome for iOS), so the web client on an iPhone is unsupported/unreliable territory. The browser client remains useful for *Jett's* side (light setup clicks from a desktop-class browser, per the prior route file) — but **Faceless's phone path is the app, full stop.**

## 3. Step by step: what Faceless does from the phone, and how each feels

| Step | By touch on the iPhone | Rating |
|---|---|---|
| Create Shadow account + subscribe to Neo (shadow.tech in mobile Safari, or in-app) | Normal mobile web checkout with his own card/PayPal | ✅ Easy |
| Install Shadow PC app, sign in, start the cloud PC | Native app login; one tap to boot | ✅ Easy |
| First-run Windows setup on the streamed desktop | Taps + on-screen keyboard for name/password fields | ✅ Doable, ~5 min |
| Download + install Studio Hub from create.highrise.game (in the streamed desktop's browser) | Tap through installer; downloads are datacenter-fast | ✅ Doable — set scaling first (§1) or installer text is tiny |
| Hub installs Unity Hub + Unity 2022.3.30f1 + Studio Package | Mostly waiting; occasional install dialogs | ✅ Supervise only |
| **Sign into Unity Hub** (his Unity account, free personal license) | Type email/password on the virtual keyboard inside the stream; any 2FA code arrives on this same phone — switching apps to read it is the one awkward moment; the stream session survives a brief app switch, but he should copy the code before switching back | ⚠️ Doable, fiddly |
| **Sign into his Highrise account inside Unity** | Same pattern as above — his credentials, typed by him, never shared | ⚠️ Doable, fiddly |
| Create the project (Studio Hub → New Project → Basic Template) | A few taps + typing the world name | ✅ Easy |
| **Answer Unity dialogs during builds** ("If Unity asks for permission or shows a dialog, answer it: the agent can't" — Highrise's AI-agent guide) | Dialogs are big modal buttons (Allow / OK / Yes) — the single best-suited touch task in the whole flow | ✅ Easy |
| Press **Play** to test, watch the play-test | One tap; watching a streamed play-test on the phone screen is fine | ✅ Easy |
| **Upload** in Unity → Creator Portal → **Release → Publish** | Portal is a web page in the streamed browser; version number typed on virtual keyboard; Publish is one tap | ✅ Doable |

## 4. What is painful or impossible by pure touch — stated plainly

These are **building** tasks, not supervision tasks — listed so nobody promises him he'll decorate a world with his thumb:

- **Dragging objects in Unity's 3D Scene view** — touch-drag maps to mouse-drag, but there is no precision: no hover state, no scroll-wheel zoom, no middle-mouse pan, no Alt/Ctrl modifier drags. Placing furniture this way is effectively **impossible to do well**.
- **Gizmo work** (move/rotate/scale handles) — the handles are a few pixels wide at phone scale; even at 200% Windows scaling they're fingertip-hostile. **Painful to impossible.**
- **Right-click context menus** — depend on long-press emulation in Touch mode; inconsistent. **Painful.**
- **Typing code (Lua) or long text** — the iOS virtual keyboard inside a stream covers half the screen and lacks easy Esc/Tab/brackets flow. A paragraph is misery; a world name or a version number is fine. **Impossible for real scripting.**
- **Reading dense Inspector panels / long error logs** — possible with lower stream resolution + scaling, but slow pinch-zoom reading. **Painful.**
- **Long sessions** — holding a phone in landscape supervising a multi-hour build is fatiguing; battery drain during streaming is heavy (stay on a charger).

**The two upgrades that erase most of this, if he wants them:** (1) a **Bluetooth mouse and keyboard** paired to the iPhone — Shadow explicitly supports them and they work inside the streamed Windows exactly as on a desktop; (2) casting the phone to a TV (the Shadow app also runs on tvOS) for supervision comfort. Neither is required for the route to work.

## 5. Exact steps (phone-only)

1. **Faceless, on the iPhone (~10–15 min):** Safari → shadow.tech → create his account → subscribe to **Shadow PC Neo ($37.99/mo, no commitment)** with his own payment.
2. **Faceless:** App Store → install **Shadow PC** (official app, iOS 15+) → sign in → start the PC → let Windows finish first-run setup.
3. **Faceless, before anything else (~2 min):** in the streamed desktop, set **Windows display scaling to 150–200%** and, if text is still small, a custom stream resolution (~1600×900). Landscape, on charger, on 5 GHz Wi-Fi.
4. **Faceless, Jett guiding live (~30–60 min, mostly downloads):** in the streamed browser go to create.highrise.game → install **Studio Hub** → Hub installs Unity Hub, **Unity 2022.3.30f1**, Studio Package → **he** signs into Unity Hub (free personal license) and **his Highrise account in Unity** → Studio Hub → **New Project → Basic Template**.
5. **Faceless (~10 min):** in the project folder on the Shadow PC, install the AI agent (Claude Code or Codex) per Highrise's AI-agent guide and/or set up the private Git sync — Jett supplies the exact instructions and the world design + staged prompts; Jett authors Lua/files via sync.
6. **Build sessions, Faceless present on the phone:** agent/Jett build → he taps through any Unity dialogs → he presses **Play** to check → fixes loop → when ready, **he** clicks **Upload** in Unity → Creator Portal → **Builds → Release → Publish**.

**Time estimate:** ~1–2 hours from signup to an open, signed-in empty project (same as the desktop route — the phone adds friction to typing, not to downloads), then ~1–3 hours of build iteration to a first testable small world. Total spend to first published world: **one month of Shadow Neo, $37.99**.

**First step for Faceless:** install the Shadow PC app and create the Shadow account from the phone — everything else waits on the cloud PC existing.

## Sources
- Shadow PC iOS app — App Store listing (iOS 15.0+, peripherals incl. mouse/keyboard, native-resolution auto-scaling): https://apps.apple.com/us/app/shadow-pc/id1446621967
- Shadow PC app feature set (virtual touch controller, Bluetooth keyboard/mouse/controller support, Companion mode, second-screen): https://play.google.com/store/apps/details/Shadow_PC?id=com.blade.shadowcloudgaming&hl=en (same feature set as iOS app); Touch mouse mode gesture option per iOS release notes: https://iphone.apkpure.com/app/shadow-app/com.blade.shadowv2
- Shadow support — resolution/refresh setup (automatic resolution on iOS app, custom resolutions): https://support.shadow.tech/hc/en-us/articles/33567693323665-Set-up-your-Resolution-and-Refresh-rate-on-your-Shadow-PC
- Shadow FAQ / phone streaming (15 Mb/s floor, 5 GHz Wi-Fi recommended, iOS app + browser access, install-anything full PC): https://shadow.tech/en-ca/faq/ ; phone browser requires H.264 in a Chromium-based browser: https://shadow.tech/eu/blog/how-to-play-palworld-on-iphone-android/
- Shadow session terms (hours/month, session length, idle shutdown; Neo $37.99, 210 hrs): https://shadow.tech/us/gaming/wow-forever/ and `ROUTE_CLOUD_WINDOWS.md` in this folder
- Highrise AI-agent guide (agent works in the open Unity project; human must answer Unity dialogs) and Studio setup/publish flow — via `FEASIBILITY.md` and `STUDIO_SETUP.md` in `~/workspace/highrise-bot/world-building/`
- Running desktop apps on iPhone via cloud PC (phone as display/input terminal; input-method caveats): http://umatechnology.org/how-to-run-desktop-apps-and-games-on-an-iphone-with-cloud-pc-services/
