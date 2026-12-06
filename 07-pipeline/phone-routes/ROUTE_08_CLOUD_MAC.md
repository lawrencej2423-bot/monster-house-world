# Route 8 of 10 — Rented Cloud Mac, Streamed to the Phone

**Scope note:** This is about a **rented** cloud Mac (MacinCloud, HostMyApple, MacStadium, AWS EC2 Mac, etc.) — not Faceless's own Mac, which he asked us to stop focusing on. Question: can a rented Mac run Highrise Studio Hub + Unity 2022.3.30f1, be steered from his iPhone, what does it cost, and how does Jett do the building work in the project? Researched 2026-11-22. No signups, no payments, no credentials handled.

## Short verdict

**Technically yes — a rented dedicated Mac is a fully valid Studio machine, and it's the most "set-and-forget" of the Mac options. But it costs roughly 1.5–2.5× an equivalent cloud Windows box, and phone control is babysitting-grade, not building-grade.** The Mac itself does the heavy lifting via an AI agent installed on it (Highrise's official path) or via folder sync — the phone is just Faceless's window for sign-ins and Unity dialogs. Best value picks: **HostMyApple dedicated M1 16 GB at $84.99/mo** or **MacinCloud Dedicated** (full admin; M4 16 GB ~$164/mo). AWS EC2 Mac is cheapest for a single day ($15.60 minimum) but punitive always-on (~$475/mo) and has the roughest setup.

## 1. Can a rented Mac run Studio Hub + Unity 2022.3.30f1?

Yes, with the right tier:

- Highrise Studio Hub is a **Windows-or-Mac installer**; Hub installs Unity Hub/Editor and the Studio Package, and **Highrise Studio currently supports Unity 2022.3.30f1** (Highrise Lecture 2). The Hub runs identically on macOS — there is no feature penalty vs Windows.
- Unity 2022.3 on macOS needs macOS Mojave 10.14+ (Intel) / Big Sur 11+ (Apple silicon), a Metal-capable GPU, and Rosetta 2 on Apple silicon for some editor variants (Unity 2022.3 system requirements). Every Apple-silicon rental below ships a current macOS (Sonoma/Sequoia/Tahoe), so this is satisfied.
- **RAM is the real gate.** Unity Editor + a Studio project wants 16 GB to be comfortable. The 8 GB tiers (MacinCloud Intel $59/mo, MacStadium M2.S $109/mo, HostMyApple M1 8 GB $69.99/mo) will open Unity but will swap heavily on scene work — workable for a small world, miserable for a big one. **Treat 16 GB as the minimum sensible spec.**
- **Admin rights are required** (installing Hub, Unity, licenses). That rules out MacinCloud's cheap shared tiers: Pay-As-You-Go (from $1/hr / $4/day) and Managed (from $25/mo) explicitly have **no admin/root access** — Unity/Hub installs are not viable there. Only **Dedicated** tiers (full admin/root/sudo) work.

## 2. Provider rundown (prices checked 2026-11-22, USD, before tax)

| Provider / plan | Spec | Price | Admin | Notes |
|---|---|---|---|---|
| **HostMyApple Dedicated M1 16 GB** | M1, 16 GB, 256 GB | **$84.99/mo** | Full root | Cheapest 16 GB whole-Mac. M1 8 GB $69.99/mo; M4 16 GB $119.99/mo. Monthly only, no daily plan. |
| **MacinCloud Dedicated — Intel** | Intel 4-core, 8 GB, 120 GB, Sonoma | $59/mo | Full admin/root/sudo | Cheapest dedicated overall, but 8 GB RAM is below the comfort line. |
| **MacinCloud Dedicated — M1 / M2 / M4** | 8–16 GB, 250 GB | $129 / $145 / $165/mo | Full admin/root/sudo | Static IP; VNC or 3rd-party apps; RDP add-on on M2/M4. No trial on Dedicated. |
| **MacStadium M4.S** | M4 10-core, 16 GB, 256 GB | $149/mo | Root included | Enterprise-grade (SOC 2), Atlanta/Vegas/Dublin. M2.S 8 GB $109/mo; M4.M 24 GB $249/mo. Prepaid monthly. |
| **AWS EC2 Mac `mac2` (M1)** | M1, 16 GB, EBS extra | $0.65/hr, **24-hr minimum = $15.60/day**; ~$475/mo always-on | Full (your AWS account) | Best for a one-day burst, worst for always-on. Per-second billing after the 24-hr minimum (Apple licensing rule). |
| **AWS EC2 Mac `mac-m4`** | M4, 24 GB | $1.23/hr; $29.52/day minimum; ~$898/mo always-on | Full | Only makes sense for short, scheduled sessions. |
| **Scaleway Mac mini M4-S** (EU) | M4 | ~€0.22/hr, 24-hr minimum (~€5.28/day) | Full | Cheapest burst option found, but Paris region only — latency from California hurts interactive use. |

Day-rate reality check: no mainstream US provider sells a true admin-rights Mac by the day except AWS EC2 Mac ($15.60 minimum per allocation) — MacinCloud's $4/day tier has no admin, and HostMyApple/MacStadium are monthly-only. So "try it for a weekend" = one EC2 Mac day (~$16) or one month of HostMyApple ($70–85).

## 3. Controlling it from an iPhone — quality

- **What you connect with:** MacinCloud Dedicated supports **VNC, third-party apps, an HTML5 browser client, and RDP (add-on on M2/M4)**; HostMyApple and MacStadium offer remote desktop + SSH. On iOS the realistic clients are **Jump Desktop** (its Fluid protocol is the smoothest touch remote desktop on iOS; one-time $29.99, free Connect agent on the Mac), **Screens 5** (native Mac Screen Sharing login), or **RealVNC Viewer** (free; needs RealVNC Server on the Mac). Microsoft's Remote Desktop iOS app works where RDP is enabled.
- **Honest quality rating: fine for supervision, bad for construction.** On a phone screen, Unity's multi-panel editor is tiny; pinch-zoom + trackpad-mode gestures make sign-in screens, license prompts, Unity permission dialogs, and hitting Upload/Publish perfectly doable — those are exactly the steps only Faceless can do. Dragging furniture around a 3D scene tile-by-tile from a phone is slow and error-prone; nobody should build that way. That's fine, because in this route **he doesn't build — the agent on the Mac does** (see §4); the phone is his key and his eyes, not his hands.
- **Latency:** a US data center (Atlanta/Denver/Las Vegas) from California adds noticeable but tolerable lag for dialog-tapping; EU (Scaleway Paris) would feel mushy. Prefer a US provider.

## 4. How Jett works in the project on a rented Mac

Two models, same as the official path (see `../FEASIBILITY.md` §1/§5):

- **Model A — Agent installed on the Mac (official Highrise path, smoothest).** Faceless rents the Mac, connects once from his phone, installs Studio Hub → Unity 2022.3.30f1 → creates the Basic Template project → signs into Unity (free personal license) and into his Highrise account in Unity — all sign-ins are his, done through the phone remote session. Then an AI coding agent (Claude Code or Codex — the two agents Highrise's guide names) is installed **on the Mac**, opened in a terminal in the project folder, and given the world description. It runs `Library/Highrise/hr hr_guide`, edits scenes, writes Lua, and play-tests in the open Unity, exactly as Highrise documents. Jett's role: supply the exact world design and the prompt/description, then review the Lua/scene output and direct fixes — the same division of labor as Route B1 in the feasibility report, except the "user's computer" is rented and always-on, so no scheduling around Faceless's own machine.
- **Model B — Folder sync, Jett authors the files.** The project folder is just files (scene YAML, Lua, settings). Sync it between the rented Mac and Jett's workspace via a **private Git repo** (cleanest) or shared folder. Jett literally authors/edits scenes and Lua from here; the Mac (Unity left open, or re-opened on demand) picks up the changes; Faceless taps Play/Upload from his phone. SSH/terminal access on dedicated tiers (MacinCloud Dedicated and HostMyApple both advertise SSH/root) also lets file transfers and scripted steps run without a GUI session. Limits, same as feasibility Route B2: Jett can't run `hr` commands or see the 3D render from here — iteration is edit → pull on the Mac → Faceless plays and reports/screenshots → Jett adjusts.
- **Why the rented Mac beats Jett's VM for this:** it's a real, always-on macOS machine with a GPU and no reboot cycle — the three things that killed the build on Jett's Linux VM (no Linux Hub, no GPU, host reboots every few hours). Unity can simply stay open on it.

## 5. Cloud Mac vs cloud Windows — brief comparison

| | Cloud Mac (this route) | Cloud Windows |
|---|---|---|
| Studio Hub support | ✅ Full (Mac installer) | ✅ Full (Windows installer) |
| Cheapest workable spec (16 GB, admin) | **$84.99/mo** (HostMyApple M1 16 GB); $149–165/mo at MacStadium/MacinCloud | **$66/mo** Windows 365 (4 vCPU/16 GB/128 GB); Azure VM D4s_v5 ≈ $0.19/hr (~$45–65/mo at 10 hr/day with auto-shutdown, ~$140/mo always-on) |
| Short burst | AWS EC2 Mac $15.60/day minimum | Azure hourly VM, no 24-hr minimum — cheaper and more flexible |
| Phone control | VNC/RDP apps (Jump/Screens/RealVNC); good for dialogs | RDP is native and Windows 365 has a polished web/iOS client — slightly smoother |
| Friction | Higher: fewer providers, monthly minimums at the good ones, Apple-licensing 24-hr rule on AWS | Lower: commodity pricing, hourly billing, more tooling |
| Functional advantage for Highrise | **None** — Hub/Unity behave the same on both | **None** |

**Bottom line of the comparison:** choose the cloud Mac only if Faceless prefers macOS or a set-and-forget dedicated box; on pure price and friction, cloud Windows wins by roughly $20–100/mo at the spec Studio needs. Either one unblocks the build; neither lets the phone do the placing — the agent does that on the machine.

## 6. Exact next step if Faceless picks Route 8

1. Faceless rents **HostMyApple Dedicated M1 16 GB ($84.99/mo)** — or MacinCloud Dedicated M4 ($165/mo) if he wants the newest chip — in his own name, paying himself. (One-day trial alternative: AWS EC2 Mac `mac2`, $15.60 for the 24-hr minimum.)
2. From his iPhone, he connects (Jump Desktop or the provider's browser client), installs Studio Hub, lets it install Unity 2022.3.30f1 + Studio Package, creates a Basic Template project, and signs into Unity + his Highrise account himself. Est. 30–60 min, mostly downloads.
3. Pick Model A (agent installed on the Mac, driven by Jett's design/prompt) or Model B (Git sync; Jett authors files). Jett then builds to the REAL GAMBLERS design spec already written (`../DESIGN.md`, `../SCRIPTS.md`, `../ASSETS.md`).
4. Faceless's ongoing role from the phone: answer Unity dialogs, press Play to test, Upload → Creator Portal → Release → Publish (`../PUBLISH.md`).

## Sources
- Highrise — Lecture 2: Installing Tools (Hub "Windows or Mac"; Unity 2022.3.30f1): https://create.highrise.game/learn/studio/create/beginner-guide/lecture-two
- Highrise — Build a World with an AI Agent: https://production-create.highrise.game/learn/studio/basics/build-with-an-ai-agent
- Unity — System requirements for Unity 2022.3: https://docs.unity.cn/2022.3/Documentation/Manual/system-requirements
- MacinCloud — Dedicated Server plans & pricing: https://www.macincloud.com/pages/dedicated.html and http://checkout.macincloud.com
- HostMyApple — dedicated/VPS pricing (via provider pages as compiled Oct–Nov 2026): https://figment.so/blog/mac-figment-vs-hostmyapple ; https://www.macrent.cloud/blog/cloud-mac-rental-compared
- MacStadium — pricing: https://macrun.dev/macstadium-alternative ; https://pricingsaas.com/companies/macstadium
- AWS EC2 Mac — pricing & 24-hr minimum: https://macrun.dev/ec2-mac-alternative ; https://figment.so/blog/mac-figment-vs-aws
- Windows 365 Enterprise pricing: https://www.microsoft.com/en-za/windows-365/enterprise/compare-plans-pricing ; AVD D4s_v5 costings: https://www.epcgroup.net/windows-365-vs-azure-virtual-desktop-which-is-better-for-programmers
- iOS remote control (Jump Desktop Fluid, Screens 5, RealVNC Viewer): https://apps.apple.com/us/app/jump-desktop-rdp-vnc-fluid/id364876095 ; https://vnc.com/vnc-ipad/
- Prior findings: `../FEASIBILITY.md` (this workspace, 2026-11-22)
