# Phone Route 2 — Jett drives a cloud PC through his own live browser

**Question:** Could Jett's live browser (`browser.browse`) operate a browser-based cloud desktop
(Shadow at pc.shadow.tech, Windows 365 at windows.cloud.microsoft, Vagon, or similar) well enough to
open Highrise Studio Hub/Unity, run an AI agent in the project folder, and place objects — with
Faceless only on his phone?

**Verdict: ❌ NO as the building method. Marginal only as a coarse remote control.**
The cloud PC itself can run Studio/Unity (Shadow and Vagon have real GPUs). The failure is the
*control channel*: Jett would be driving a video stream, not a desktop. Object placement in Unity's
3D viewport through a compressed video feed, by coordinate clicks, is not reliable enough to build a
world. If a cloud PC is used at all, the AI agent should run **on** the cloud PC (Route 1 territory),
not be puppeteered through a browser tab.

---

## Why the control channel fails

### 1. A streamed desktop is pixels, not a page
All three services deliver the desktop as an encoded video stream; the web page contains a
canvas/video element, and the remote machine's UI has **no DOM** inside it.

- Shadow PC in Browser: requires **H.264 video codec support**, streams up to 2K at 60 Hz, is
  explicitly **early access**, and Shadow notes known issues with some screen resolutions/aspect
  ratios (support.shadow.tech FAQ).
- Vagon: "the remote machine renders its screen and encodes it as a live video stream… your keyboard,
  mouse, and touch inputs travel back the other way" — up to 4K/60 (vagon.io).
- Windows 365 web client: the Cloud PC is streamed to the browser; "Open in browser" is **not
  available for mobile devices** (Microsoft Learn).

Browser automation works by reading page structure and clicking elements. Inside a video canvas
there are no elements — only screenshots and raw (x, y) clicks. Every action becomes: screenshot →
guess coordinates → click → screenshot again to check. That loop is slow, and each step can silently
land wrong.

### 2. Precision work is exactly what breaks
Building in Highrise Studio means Unity's Scene view: dragging objects, pulling transform gizmos,
right-drag orbiting, scroll zooming, snapping, typing values in the Inspector. Through the stream:

- **Video compression + scaling:** the stream may render at a different resolution than the browser
  tab displays it at (Shadow documents resolution/aspect-ratio issues), so screenshot coordinates
  don't map 1:1 to desktop coordinates; small offsets compound across a drag.
- **Latency:** each drag is open-loop — Jett can't feel when a drag "catches" a gizmo handle; a few
  hundred ms of stream lag turns a 10-pixel nudge into an overshoot.
- **Drag-and-hold operations** (gizmo moves, orbit, marquee select) are the least reliable class of
  automated input even on a local machine; over WebRTC they are guesswork.
- Result: coarse placement ("put a table roughly here") might eventually land; the aligned,
  anchored, sit-able placement the design spec calls for would take many error-prone passes, with no
  reliable way to verify exact positions except squinting at a compressed screenshot.

### 3. Sign-in screens are hard stops Jett must not cross
Every layer of this stack starts with a sign-in Jett may not perform:

- Shadow account login at pc.shadow.tech; Windows/Microsoft sign-in on Windows 365 (which also
  requires an organisation/Business subscription provisioned by an admin — it is not a consumer
  click-and-buy gaming PC, and standard tiers have no GPU for Unity's viewport).
- Unity sign-in and **Highrise account sign-in inside Unity** (Getting Started, Step 3: "Sign in to
  your Highrise account via the Sign In button") — required before Upload/Publish.
- Faceless would have to take over the browser session and sign in himself at each layer, then hand
  control back — and automated-browser fingerprints commonly trigger extra verification/CAPTCHA on
  Microsoft and game logins, which can lock the session mid-build.
- Shadow's browser client also pops **browser permission prompts** (microphone, clipboard) that sit
  outside the stream and interrupt control.

### 4. Dialogs break the official AI-agent flow too
Highrise's own AI-agent guide says the quiet part plainly: *"If Unity asks for permission or shows a
dialog, answer it: the agent can't."* That warning is about an agent running **locally** on the
machine. A pixel-driving remote agent is worse off: installer dialogs, Unity license prompts,
"missing command line tools — install?" prompts, crash-recovery dialogs, and Upload confirmations
all appear as flat pixels, some modal, some timed, and any one of them stalls the session until a
human looks at it.

### 5. "Run an AI agent in the project folder" doesn't fit this channel either
The official path is a terminal **on the same machine as the project**: open a terminal in the
project folder, start Claude Code/Codex, and it drives `Library/Highrise/hr` (`hr_guide`, scene
edits, Lua, play-test) directly. Through the browser stream Jett would have to click-open a terminal
and inject long prompts/commands keystroke-by-keystroke into a video feed — clipboard paste into the
stream is permission-gated and unreliable (Shadow requests clipboard permission; it is not
guaranteed). If the cloud PC exists, the sane design is: agent runs locally on the cloud PC with
Jett's design + prompt (see the cloud-Windows route), and Jett supervises — not Jett typing through
glass.

---

## Service-by-service fit (as a desktop, ignoring the control problem)

| Service | Browser client | GPU for Unity | Sign-up friction | Notes |
|---|---|---|---|---|
| **Shadow PC** (pc.shadow.tech) | Yes — Chromium browsers, H.264, early access, ≤2K/60 | Yes, dedicated GPU, full Windows 11 PC | Consumer subscription, user must buy + sign in | Best "real PC" feel; browser mode is the *backup* access mode, native app is primary |
| **Vagon** | Yes — browser-first, 4K/60, per-minute billing | Yes — NVIDIA T4/A10G tiers; explicitly markets streaming Unity/Unreal | Consumer, prepaid credits, user must buy + sign in | Best technical fit for Unity of the three; same canvas problem |
| **Windows 365** (windows.cloud.microsoft) | Yes — modern browser; **not on mobile devices** | Standard tiers: **no GPU** — poor for Unity 3D viewport | Business/Enterprise provisioning via admin + Microsoft account | Wrong product for this job |

---

## What Jett could vs couldn't do through the browser stream

**Could (coarse, supervised):**
- Open the cloud-PC web client after Faceless signs in himself, and read the desktop state from
  screenshots.
- Click large, static targets: launch Studio Hub/Unity from a desktop icon, press Play, press Upload.
- Watch a play-test and report what the world looks like.
- Nudge a session unstuck when a known dialog is on screen (if it can be identified from a screenshot).

**Could not (reliably or at all):**
- Enter any credential, code, or sign-in — Shadow, Microsoft, Unity, or Highrise. Ever.
- Place, drag, rotate, or align objects in Unity's Scene view to spec (gizmo drags over a laggy,
  rescaled video stream).
- Type long prompts/scripts into a terminal inside the stream with confidence they arrived intact.
- Answer the permission/install dialogs the Highrise guide itself says an agent can't answer.
- Guarantee a finished, verified build — every verification is another compressed screenshot.

---

## Bottom line for the phone-only goal
Route 2 keeps Faceless on his phone, but it makes Jett the *worst possible driver* of the one tool
(Unity) that demands precision. If a cloud PC is rented, spend the same money and let the AI agent
run **on** that PC from Jett's written design/prompt while Faceless signs in from his phone browser
only at the moments only he can. Jett-through-the-browser is, at best, the supervisor's window —
not the builder's hands.

## Sources
- Shadow PC in Browser FAQ — H.264 requirement, early access, resolution issues, permissions, 2K/60: https://support.shadow.tech/hc/en-us/articles/32731806257297-Shadow-PC-in-Browser-FAQ
- Microsoft Learn — Accessing Cloud PCs (windows.cloud.microsoft web client; "Open in browser" not available for mobile devices; browser/OS requirements): https://learn.microsoft.com/hi-in/windows-365/end-user-access-cloud-pc
- Vagon — cloud workstation streamed to the browser at 4K/60; "pixels are encoded and streamed… inputs travel back": https://vagon.io/blog/how-to-get-an-ubuntu-desktop-in-the-cloud and AWS Marketplace listing: https://aws.amazon.com/marketplace/pp/prodview-vooix2qxihg7y
- Highrise Create — Build a World with an AI Agent (agent runs in a terminal in the project folder; `Library/Highrise/hr`; "If Unity asks for permission or shows a dialog, answer it: the agent can't"): https://production-create.highrise.game/learn/studio/basics/build-with-an-ai-agent
- Highrise Create — Getting Started with Highrise Studio (Studio Hub → Unity 2022.3.30f1; sign in to Highrise account in Unity; Upload): https://liveops-create.highrise.game/learn/studio/basics/getting-started
