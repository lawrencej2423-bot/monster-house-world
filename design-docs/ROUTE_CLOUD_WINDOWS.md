# Route: Rent a Cloud Windows Machine and Build the Highrise World There

**Question:** Highrise Studio Hub is Windows/Mac only (see `FEASIBILITY.md`), so Jett's Linux VM can't run Studio/Unity. Can a **rented cloud Windows machine** run Studio Hub + Unity 2022.3.30f1 instead — with Faceless signing into Highrise/Unity himself once, and Jett doing the building work in the Studio project folder?

**Short verdict: ✅ Yes, this route is real.** A cloud Windows PC is just a Windows PC: Studio Hub installs on it, Unity 2022.3.30f1 runs on its GPU, and the project folder on it can be worked in two ways (an AI agent running on that machine, and/or folder sync back to Jett). The best fit is a consumer cloud PC — **Shadow PC (Neo, $37.99/mo)** for a flat monthly rate, or **Vagon (~$1–2.27/hr while running + $7.99/mo storage)** for pay-per-use bursts. The enterprise options (Windows 365 GPU, Azure VM, AWS WorkSpaces) all work technically but cost more and/or take much more setup. **Paperspace is out** — its Windows templates are closed to new users. In every case the account, the payment, and the Highrise/Unity sign-ins are Faceless's alone; Jett never signs up, pays, or handles credentials.

Researched 2026-11-22. Prices are published list prices as of Nov 2026 and change often — re-check on the provider's own page before paying.

---

## 1. The options, one by one

### ⭐ Shadow PC — best fit (consumer cloud PC with a real GPU)
- **What it is:** A full, persistent Windows 11 PC in the cloud with an NVIDIA RTX GPU. "Unlike cloud-gaming services, you can install and run any game, app, or software: there's no restricted catalog" — installs, saves and mods persist between sessions. That means full admin control: Studio Hub, Unity, VS Code, a terminal, Git — anything Faceless would install on a home PC.
- **Browser client:** Yes. Shadow runs in a browser at **pc.shadow.tech**, plus apps for Windows/Mac/Linux/iOS/Android. A browser-streamed desktop is the kind of page Jett's live browser could plausibly operate for light tasks (opening apps, clicking through dialogs). Honest limit: driving a 3D editor over a streamed desktop through a browser is slow and imprecise — it's a fallback for clicks and dialogs, not the main building method (see §2).
- **GPU/display adequacy for Unity:** Neo tier = RTX 4060-class graphics (NVIDIA RTX 2000 Ada, 16 GB VRAM per secondary sources), 8 vCores, **16 GB RAM**, 512 GB SSD — comfortably above Unity 2022.3's 8 GB RAM recommendation and a real OpenGL/Vulkan GPU, unlike Jett's VM. Power tier ($54.99/mo) steps up to RTX 3070 Ti-class (RTX A4500, 20 GB VRAM), 28 GB RAM.
- **Cost:** Neo Lite **$29.99/mo** (120 hrs/mo, 4-hour sessions, 256 GB SSD); **Neo $37.99/mo** (210 hrs/mo, 512 GB SSD); Power $54.99/mo. **No commitment** — cancel after the build if he wants. Storage expandable to 5 TB.
- **Who creates/pays:** Faceless, with his own card/PayPal. It's a normal consumer subscription.
- **Caveats:** Session/hour caps on cheaper tiers (Neo's 210 hrs/mo is plenty for build sessions; Lite's 4-hour session cap could interrupt a long play-test streak less than it sounds — sessions can be restarted). The machine is his to maintain like any PC (Windows updates etc.). Availability is by country; he's in the US, which Shadow serves.

### Vagon — cheapest for short build bursts (browser-native, billed by the minute)
- **What it is:** A Windows cloud computer that runs **entirely in the browser** (no client app at all), aimed at creative pros; Unity, Unreal, Blender and Premiere are named use cases, with pre-installed apps and file sync. Full desktop — install your own software.
- **Browser client:** Yes — browser-only by design, which makes it the most plausible of all for Jett's browser to open and operate the desktop stream directly (same streamed-desktop precision caveat as Shadow).
- **GPU/display adequacy:** GPU tiers: **Planet** (Tesla T4 16 GB, 4 cores, 16 GB RAM) **$0.99/hr**; **Spark** (RTX A10G 24 GB, 4 cores, 16 GB RAM) **$1.67/hr**; **Flame** (A10G, 8 cores, 32 GB RAM) **$2.27/hr**. All adequate for Unity 2022.3; Flame gives the most headroom.
- **Cost:** **$7.99/mo storage** (keeps the machine's data between sessions) + usage billed **per minute** only while running. Example: 10 hours of building on Spark ≈ $16.70 + $7.99 storage. Trial from $0.99 (1 hour + 7 days storage).
- **Who creates/pays:** Faceless; usage is paid from a prepaid balance he tops up.
- **Caveats:** Rates vary by region; outbound data over 10 GB/mo costs extra (Unity/Studio downloads are *inbound* to the machine, but syncing a big project folder *out* repeatedly could add up — Git sync of text/Lua files is tiny by comparison). Per-minute billing means someone has to remember to stop the machine after sessions.

### Azure Windows VM (NVads A10 v5) — works, but enterprise-grade friction
- **What it is:** A raw Windows VM on Microsoft Azure with a fractional NVIDIA A10 GPU (NV6ads = 1/6 A10, 6 vCPU, 55 GB RAM; NV12ads = 1/3 A10, 12 vCPU, 110 GB RAM). Full admin; install anything. **Azure Virtual Desktop is the multi-user enterprise layer on top of these VMs — for one person it's unnecessary; a single VM is the route.**
- **Browser client:** Yes, indirectly — connect by normal Remote Desktop, or through **Azure Bastion**, which gives browser-based RDP in the Azure portal. Plausible for Jett's browser to operate for light tasks, with the same streamed-desktop caveat.
- **GPU/display adequacy:** More than adequate — these sizes are built for "graphics rendering, simulation, and virtual desktops" with the NVIDIA RTX Virtual Workstation license included.
- **Cost:** Pay-as-you-go while running: NV12ads A10 v5 with Windows ≈ **$1.46/hr** in East US (Azure retail list via pricing trackers, Nov 2026); NV6ads continuous ≈ $331/mo Linux list, Windows higher. Left running 24/7 that's ~$1,000/mo — so it must be **stopped/deallocated between build sessions** (a few hours of building ≈ a few dollars). Plus disk costs.
- **Who creates/pays:** Faceless creates an Azure account/subscription with his own card. **Friction is the real cost:** Azure signup, finding the size in a region, and GPU sizes commonly need a **quota increase request** before the first VM can be created. Setup is measured in hours of portal work, not minutes.
- **Verdict:** Real, but overkill unless he already has Azure.

### Windows 365 Cloud PC — real, but the GPU tiers are business-priced
- **What it is:** Microsoft's per-user Cloud PC. Web access is first-class: users go to **windows.cloud.microsoft** and pick **"Open in browser"** to run the Cloud PC in the web client (Microsoft Learn, "Accessing Cloud PCs") — the cleanest browser client of the enterprise options.
- **GPU/display adequacy:** ⚠️ Split answer. Windows 365 **Business** plans (up to 16 vCPU / 64 GB / 1 TB, $255.20/mo) have **no GPU** — Unity's editor wants a real OpenGL/Vulkan GPU, so CPU-rendered Unity is a gamble. GPU Cloud PCs exist **only on Enterprise/Flex**: GPU Select (4 GB vRAM, one 1080p display) **$310/user/mo**, GPU Standard (8 GB vRAM) **$537/user/mo**, Super $1,029, Max $1,914.
- **Cost:** As above — the cheapest GPU option is ~8× Shadow Neo per month.
- **Who creates/pays:** Faceless, but Enterprise also requires qualifying Microsoft licensing (Windows/Intune/Entra ID prerequisites) and admin provisioning — it's sold as an IT-managed business product, not a five-minute consumer signup.
- **Verdict:** Technically real, practically the worst value for one person building one world.

### Amazon WorkSpaces — real GPU desktops, enterprise setup
- **What it is:** AWS's managed Windows desktops, including GPU bundles: **Graphics.g4dn** (4 vCPU, 16 GB, 1 GPU / 16 GiB VRAM) and newer Graphics.g6/g7 bundles (AWS docs, "Bundle options for WorkSpaces Personal").
- **Browser client:** Yes — WorkSpaces supports access from supported web browsers as well as native clients.
- **GPU/display adequacy:** Graphics bundles are proper GPU desktops; adequate for Unity.
- **Cost:** Third-party trackers put Graphics.g4dn at roughly **$320/mo AlwaysOn**, or AutoStop hourly (~$19/mo base + ~$1.51/hr at PowerPro level; GPU bundles higher) — AWS's own pricing is bundle/region/storage-dependent, so treat these as ballparks, not quotes.
- **Who creates/pays:** Faceless, via an AWS account — and WorkSpaces needs AWS-side setup (a directory for users, bundle/image management) that is much heavier than a consumer cloud PC signup.
- **Verdict:** Works, but the setup-to-building ratio is poor for this project. (A plain EC2 Windows GPU instance, e.g. g5/g6 families, is the same story: full control, RDP access, ~$1+/hr while running, AWS account friction.)

### Paperspace (by DigitalOcean) — ❌ not viable for a new user
- Paperspace Core used to be the creator-friendly pick (Windows GPU desktops from ~$0.45–0.76/hr, in-browser streaming). But since the DigitalOcean acquisition, **Windows templates are closed to new users** (since July 2024, per multiple Nov 2026 sources), DigitalOcean's own FAQ says existing users keep legacy access while **new users should use DigitalOcean's AI products instead** — and DigitalOcean GPU Droplets are Linux compute VMs, not Windows desktops you can run Studio Hub on. Faceless has no existing Paperspace account on record, so this door is closed.

---

## 2. Once Faceless signs in on the cloud PC, how does Jett actually build?

Two working methods, which combine well. (Same division of labor as Route B in `FEASIBILITY.md`, except the "user's computer" is now the rented cloud PC — nobody's home machine is tied up, and the machine stays on in a datacenter.)

### Method 1 — The official AI-agent path, with the agent running ON the cloud PC ⭐ smoothest
Highrise's own guide ("Build a World with an AI Agent") is built for exactly this: an AI coding agent (Claude Code or Codex) runs in a terminal **in the project folder, on the machine where Unity is open**, runs `Library/Highrise/hr hr_guide`, then edits scenes, writes Lua, and play-tests through the `hr` launcher.
- **Faceless does (once):** create/pay for the cloud PC; open it; install Studio Hub → let it install Unity 2022.3.30f1 + Studio Package; sign into Unity Hub (Unity account, free personal license) and sign into his Highrise account in Unity; create the Basic Template project; install the agent (Claude Code or Codex) in the project folder.
- **Jett does:** write the complete world design (theme, layout, gameplay, placement lists) and the **exact prompt/description** to hand the on-machine agent, in small staged chunks; then review what the agent produced (via Method 2's sync) and write corrections, Lua fixes, and next-step prompts.
- **Precise limit:** the hands on the `hr` keyboard belong to the agent *on that machine*, following Jett's design and prompts — Jett (this Muse, on the Linux VM) does not remotely type those commands. The guide also requires a human at the Unity session for dialogs ("If Unity asks for permission or shows a dialog, answer it: the agent can't") — on a cloud PC that human is Faceless, connected to the same streamed desktop, during build sessions.

### Method 2 — Folder sync: Jett authors the files directly
A Studio project is a folder of files (scene `.unity` YAML, Lua scripts, settings). Sync that folder between the cloud PC and Jett's VM with a **private Git repo** (cleanest) or a shared cloud folder:
- **Jett does (literally authoring):** write/edit the Lua gameplay scripts and the text-authorable parts of scenes and project settings from here, and push them. This is Jett's own hands on the world's code and content.
- **Faceless / the cloud PC does:** pull the changes, (re)open the project in Unity, press **Play** to test, answer any Unity dialogs, and press **Upload** → Creator Portal → Release → Publish when a build is ready. Publishing stays in his signed-in session.
- **Precise limits:** Jett cannot run `hr`, open Unity, play-test, or see the rendered 3D scene from the VM — iteration is edit → sync → Faceless plays → screenshots/feedback → Jett adjusts. Hand-placed décor via raw scene YAML is error-prone; scripted/procedural content and Lua are where this method is strong. (Method 1 covers the delicate in-editor placing better, which is why the two combine: on-machine agent for scene work, Jett for design, Lua, and review.)

### What about Jett driving the streamed desktop directly?
Shadow (pc.shadow.tech), Vagon (browser-only), Windows 365 (windows.cloud.microsoft) and Azure (Bastion) all present the desktop **as a web page**, so a live browser session operated by Jett is *plausible* for bounded tasks — launching Studio Hub, clicking through an installer, opening the project. It is **not** a good primary building method: streamed-desktop automation is slow, drag-and-drop placement in a 3D viewport through it is unreliable, and any sign-in screen must be Faceless's own hands anyway (Jett never enters his credentials). Treat it as a helper for setup clicks, with Faceless present — not as the build pipeline.

**What Jett cannot do on any variant of this route:** create or pay for the cloud account; sign into Highrise, Unity, Microsoft, AWS, or the cloud provider as Faceless; answer Unity dialogs in real time (a human at the session must); or publish the world (Upload/Publish happen inside Faceless's signed-in Unity/Portal session).

---

## 3. Verdict

**Is it real? Yes.** Renting a cloud Windows PC removes the one hard blocker from `FEASIBILITY.md` — the OS. Studio Hub officially supports Windows, the GPU/RAM on even the cheapest recommended tiers exceed Unity 2022.3's requirements, and the machine doesn't suffer Jett's VM reboot cycle (Shadow/Vagon machines persist; an Azure VM runs until stopped). Nothing about it needs Faceless's home computer at all.

**What it costs (his money, his accounts):**
- **Recommended: Shadow PC Neo — $37.99/mo flat, no commitment** (cancel after the world ships). Neo Lite at $29.99/mo works too if 120 hrs/mo and 4-hour sessions are acceptable.
- **Budget alternative: Vagon — $7.99/mo storage + ~$0.99–2.27/hr while running.** Cheaper if building happens in a handful of focused sessions (≈$25–55 total for ~20 build hours); more expensive than Shadow if the machine sits running.
- Enterprise routes (Windows 365 GPU from $310/mo; Azure ≈$1.46/hr + quota/setup friction; WorkSpaces Graphics ≈$320/mo) are real but not worth it for this.

**Exact steps:**
1. **Faceless (first step — ~10–15 min):** go to shadow.tech, create his account, subscribe to **Shadow PC Neo** with his own payment. (Or vagon.io → start the $0.99 trial / create a computer if he'd rather pay per use.)
2. **Faceless (~5 min):** open the cloud PC (browser at pc.shadow.tech or the Shadow app) and let Windows finish its first-run setup.
3. **Faceless, with Jett guiding step-by-step (~30–60 min, mostly downloads on the cloud PC's fast connection):** install Highrise Studio Hub from create.highrise.game → Hub installs Unity Hub, **Unity 2022.3.30f1** and the Studio Package → sign into Unity Hub (free personal license) → **Sign In to his Highrise account inside Unity** → Studio Hub → New Project → **Basic Template**.
4. **Faceless (~10 min):** in the project folder, install the AI agent (Claude Code or Codex) per Highrise's AI-agent guide — and/or set up the private Git repo for the project folder and give Jett the repo access (repo access only, never account passwords).
5. **Jett (~15 min once he names the world's theme/gameplay):** deliver the world design + the staged agent prompts, and start authoring Lua/scripts via sync.
6. **Build sessions (Faceless present at the streamed desktop for dialogs):** agent/Jett build → Play-test in Unity → fix loop → **Upload in Unity → Creator Portal → Builds → Release → Publish** (Faceless clicks Publish in his session).

**Time estimate:** ~**1–2 hours** from signup to an open, signed-in, empty Studio project (most of it unattended download time on the cloud machine). First testable small world after that: roughly **1–3 hours** of build iteration (estimate, carried over from `FEASIBILITY.md` — scripted worlds faster, hand-placed décor slower). Total spend to a first published world on the recommended route: **one month of Shadow Neo, $37.99** (plus nothing for Unity/Studio — both free with a personal Unity license).

**The single first step for Faceless:** create the Shadow PC account and start the Neo subscription — everything else waits on that machine existing.

## Sources
- Highrise — Build a World with an AI Agent; Getting Started; Lecture 2 (Hub Windows/Mac, Unity 2022.3.30f1, sign-in/publish flow) — via `FEASIBILITY.md` (production-create.highrise.game / create.highrise.game).
- Unity 2022.3 system requirements (8 GB RAM recommended, real GPU) — docs.unity3d.com, via `FEASIBILITY.md`.
- Shadow PC plans/specs/pricing (Neo Lite $29.99, Neo $37.99, Power $54.99; RTX 4060-class/RTX 2000 Ada 16 GB, 16 GB RAM on Neo; RTX A4500 20 GB, 28 GB RAM on Power; browser access at pc.shadow.tech; install-anything full PC, no commitment) — shadow.tech offers as reported Nov 2026: https://startupstash.com/alternatives/shells/ ; https://gamerstogether.cz/en/shadow-pc-cloud-computer/ ; https://tech-insider.org/shadow-pc-vs-geforce-now-2026/
- Vagon pricing/specs (storage $7.99/mo; Planet T4 $0.99/hr; Spark A10G $1.67/hr; Flame $2.27/hr; browser-only; Unity named) — https://saaspartout.com/marketplace/vagon/ ; https://toolgpa.com/tools/vagon/guide ; https://vagon.io/blog/best-cloud-gaming
- Windows 365 pricing incl. GPU tiers (GPU Select $310, Standard $537, Super $1,029, Max $1,914 per user/mo; Business max $255.20, no GPU) — https://www.microsoft.com/en-us/windows-365/enterprise/all-pricing ; https://www.netsysgroup.com/blog/windows-365-pricing
- Windows 365 web client ("Open in browser" at windows.cloud.microsoft) — Microsoft Learn, Accessing Cloud PCs: https://learn.microsoft.com/hi-in/windows-365/end-user-access-cloud-pc
- Azure NV family / NVv4 / NVads A10 v5 (graphics VMs, Windows supported, RTX vWS license included) — https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/gpu-accelerated/nvv4-series ; NV12ads A10 v5 Windows pay-as-you-go ≈ $1.46/hr East US — https://azurehub.org/tools/vm-pricing/Standard_NV12ads_A10_v5/ ; https://www.economize.cloud/resources/azure/pricing/virtual-machine/nv12adsv5/
- Amazon WorkSpaces bundles (Graphics.g4dn 4 vCPU/16 GiB/1 GPU 16 GiB; Graphics.g6/g7) and browser access; Graphics pricing ballparks — https://docs.aws.amazon.com/workspaces/latest/adminguide/bundle-options.html ; https://aws.amazon.com/workspaces/pricing/ ; https://www.venn.com/learn/aws-workspace/
- Paperspace closed to new Windows users; DigitalOcean steers new users to its AI products — https://fastero.com/blog/paperspace-gradient ; https://boat.dev/compare/paperspace-vs-baseten ; https://gpu-hosting.org/paperspace-gpu-hosting/
