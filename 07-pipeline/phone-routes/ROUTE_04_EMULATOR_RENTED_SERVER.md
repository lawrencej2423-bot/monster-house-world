# ROUTE 04 — Android Emulator on a Rented Cloud Server (Bare Metal / Nested Virtualization)

**Question:** Rent a cloud server that CAN run an Android emulator well (unlike Jett's own VM, which has no `/dev/kvm`, no GPU, ~1.5 shared CPUs), run the Highrise app inside it, and let agents decorate a room in the in-app editor via ADB / scrcpy-over-web.

**Verdict up front:** Technically feasible to *run* — this is the one route where the hardware problem is genuinely solvable with money. But it is a **poor route for the actual goal** (agents placing furniture), and it carries the **highest account risk of any route investigated**: no official Highrise source permits emulator login or scripted input, and Highrise's own support docs name "exploitation through automation" as an immediate-ban example. Recommendation: **do not build on this route.** Details and evidence below.

---

## 1. Can a rented server run the emulator well? — Yes

What the emulator needs (Google's official docs): VM acceleration via a hypervisor using CPU virtualization extensions (on Linux, KVM = `/dev/kvm`), plus graphics acceleration (`-gpu host`) or a software fallback (SwiftShader). A normal cloud VM fails because the provider doesn't pass VT-x/AMD-V through; the fix is either **bare metal** (no hypervisor in the way) or a VM size with **nested virtualization** explicitly enabled.

Provider options that meet the bar:

| Option | Why it works | Cost (see sources) |
|---|---|---|
| **Hetzner dedicated (bare metal)** — e.g. EX44 (Xeon E-2136, 64 GB RAM) | True bare metal: full VT-x, real `/dev/kvm`, integrated Intel GPU. No nesting involved. Hetzner Cloud VMs do **not** qualify (no nested virt) — dedicated only. | ~€39/mo + setup (third-party review of Hetzner's lineup); Server Auction units from ~€29/mo. GPU line (GEX45, RTX PRO 4000, 64 GB RAM) is €214/mo + €209 setup — massive overkill for one emulator. |
| **OVHcloud dedicated (bare metal)** — Rise range | Same bare-metal logic: KVM available, Ryzen iGPU or SwiftShader rendering. | Rise from ~$41–70/mo (OVH US storefront, excl. tax, plus install fee). Game range ($357/mo+) is unnecessary. |
| **GCP Compute Engine** — N1/N2/C2 (Intel) with `--enable-nested-virtualization` | Nested KVM inside the VM is officially supported (Linux KVM only, not Hyper-V; E2 excluded). Google warns nested VMs lose ≥10% CPU performance. | Estimate only (not price-verified in this pass): an n2-standard-4-class VM runs roughly $100–200/mo on-demand if left on 24/7; much less if only powered during build sessions. |
| **Azure** — Dv3/Ev3, Dv5/Ev5 sizes | Nested virtualization supported on v3+ sizes, **but** the VM's security type must be Standard — Trusted Launch disables nesting. Reports of emulator flakiness on Azure even on supported sizes, and GPU N-series sizes may not offer nesting (pick GPU *or* accel, not both). | Estimate only: D4s_v5-class ≈ $150–250/mo 24/7 with Windows licensing included; Linux cheaper. |
| **AWS EC2** — two sub-routes | (a) **Bare metal** `.metal` types (c5.metal, m5.metal): direct KVM, the path Google's own android-emulator-container-scripts README names. (b) Since Feb 16, 2026, AWS also enables nested virtualization on regular C8i/M8i/R8i virtual instances — much cheaper than metal. | c5.metal $4.08/hr, m5.metal $4.608/hr on-demand Linux (us-west-2) ≈ **~$3,000–3,400/mo if run 24/7** — only sane as an hourly build-session rental (~$40–90 for a 10–20 h session). Spot metal ~$1.0–1.2/hr with interruption risk. |

**Sizing for one Highrise instance:** 4 dedicated cores, 8–16 GB RAM, any iGPU/discrete GPU or SwiftShader. Every option above clears it. The cheapest realistic entry is a Hetzner/OVH bare-metal box at **~€39–70/mo**, or an hourly AWS/GCP nested-virt VM at a few dollars per build session.

**Caveats that survive the upgrade:**
- **ARM problem:** Many Android games ship arm64-only builds. On an x86_64 emulator that means ARM translation (slow, sometimes broken) or using an ARM system image (needs an ARM host — i.e. Graviton metal at $2.46/hr+ — or nothing). Whether the Play Store will even serve Highrise to a given emulator image is untested and untestable without logging in (which this investigation did not do).
- **Play Integrity / device checks:** Emulators commonly fail Google Play Integrity attestation. If Highrise or its login flow checks it, sign-in may fail or be flagged. No source found either way — treat as an open risk, not a guarantee of failure.
- Google's own acceleration docs caution against running a VM-accelerated emulator inside another VM; nested-virt setups work in practice (docker-android is widely deployed this way) but sit outside Google's supported envelope.

## 2. Control path: ADB + scrcpy-over-web — works as plumbing

- **scrcpy** mirrors and controls an ADB device over TCP; web wrappers (e.g. ws-scrcpy-style servers, serve-droid) put that stream in a browser, and agent-facing bridges (scrcpy-mcp) already expose `tap`, `swipe`, `long_press`, `drag_drop`, screenshots, and shell to AI agents — scrcpy fast-path input ~5–10 ms, screenshots ~33 ms (vs ~500 ms over raw ADB).
- ADB itself offers `input swipe x1 y1 x2 y2 <duration>` and, on API 26+, `input draganddrop`.
- So "an agent can see the screen and inject touches on a server in another country" is **solved, off-the-shelf plumbing**. That is not where this route fails.

## 3. Can ADB injection realistically drag-and-drop furniture in Highrise's editor? — Not reliably

This is the weak link, and it's structural, not a matter of tuning:

1. **No semantic UI tree.** Highrise's editor is a Unity/3D canvas. `uiautomator dump` — the tool agents normally use to *find* buttons and items — returns little to nothing useful for game surfaces. The agent is reduced to **blind coordinate injection guided by screenshots**: look, guess pixel, drag, look again.
2. **Drag is the hardest gesture to fake.** Room editors typically require press-and-hold to "pick up" an item, then a sustained drag, then release — with the pickup threshold, drag plane (floor vs. wall), and rotation/scale handles all being separate, visually-indicated states. `input swipe` generates one linear motion event stream; `input draganddrop` helps on native Android views but game engines often don't interpret injected motion the way they interpret a real finger (pressure, tool type, and event timing all differ). Expect frequent dropped pickups, wrong-plane placements, and items landing a tile off.
3. **Iteration cost explodes.** A human decorator makes hundreds of micro-adjustments with continuous visual feedback. The agent loop is screenshot → reason → inject → screenshot, over a cloud RTT, at emulator frame rates. Placing one sofa acceptably could take minutes; a furnished room (dozens of items, per the DESIGN.md layout) becomes hours of fragile trial-and-error with no undo-friendly API — a mis-drag can move the *wrong* already-placed item.
4. **No verification or rollback.** There is no "list placed objects" call. The agent can never confirm the room state except by looking at pixels, and a crash/relogin mid-session loses track of what was already placed.

**Assessment:** taps and menu navigation (open editor, pick a category, buy/select an item) are scriptable. Precision drag-and-drop decorating of a full room is **not realistic** with current ADB/scrcpy injection — at best a slow, error-prone demo on a few large items, not a build method.

## 4. ⚠️ Account risk — the decisive problem

- **No official source blesses any part of this.** Searches of Highrise's Terms of Use and Help Center found **no mention of emulators at all** — no permission, no prohibition by name. Absence of a blessing is not a blessing.
- **What the official sources DO say:**
  - Highrise Help Center (official), "Why Was I Removed, Muted, or Banned…": serious violations can bring **immediate bans without warning**, and its examples of immediate-ban conduct include **"exploitation through automation"** and "use of multiple accounts to gain advantages." Scripted ADB input into the app is, on any plain reading, automation of the client.
  - Highrise Terms of Use §2 (User Accounts): "Users are **strictly prohibited from permitting anyone else to use their Account**." An agent-operated emulator session is someone/something else using LJAAYY's account, on a datacenter IP, on an emulated device — three anomaly signals stacked on the user's main account, the one that owns his rooms and his bots' world.
  - The same support article: "Violations tied to an account are enforceable **regardless of who performed the action**" — "the agent did it" is not a defense.
- The user's bot project already has a Multilogin history (frozen at 216 after a token regeneration). His account cannot afford another automation-shaped flag, and a ban here would take the account, the rooms, and the gold on LJAAYYBot with it.
- **Risk verdict: HIGH and asymmetric** — the upside is a decorated room; the downside is the account. Even a "successful" technical run leaves the account exposed for as long as the emulator session exists.

## 5. Bottom line

| Dimension | Rating |
|---|---|
| Server can run the emulator | ✅ Yes — bare metal (Hetzner/OVH ~€39–70/mo) or nested-virt cloud (hourly) |
| Agent control plumbing (ADB/scrcpy-web) | ✅ Off-the-shelf |
| Actually decorating via injected drags | ❌ Blind, fragile, hours per room, no state verification |
| Account safety | ⛔ "Exploitation through automation" is an official immediate-ban example; account-sharing also prohibited; **no official source permits emulator login** |
| Cost if attempted anyway | ~€39–70/mo (bare metal) or ~$40–90 per AWS-metal build session |

**Recommendation: NO-GO.** If a phone-shaped route is ever used, the only defensible variant is the user himself driving the real app on his real phone with agents advising in real time (covered by other routes) — not an emulator holding his login under scripted control.

---

## Sources

- Google, "Configure hardware acceleration for the Android Emulator" (VM acceleration via hypervisor/KVM; graphics acceleration modes incl. `-gpu host`): https://developer.android.com/studio/run/emulator-acceleration.html?authuser=002
- Cloudzy, "Best VPS for Android Emulators & BlueStacks" (nested virtualization pass-through requirement; AWS/Azure/GCP nesting support and limits; Google warns against VM-accelerated emulator inside another VM): https://astro.cloudzy.com/blog/best-vps-for-android-emulators/
- DeepWiki summary of budtmo/docker-android cloud deployment (Azure D4s_v3+, AWS m5.metal/c5.metal or nested-virt, GCP n1-standard-4 + nested-virt flag; resource minimums): https://deepwiki.com/budtmo/docker-android/7.3-cloud-deployment
- Google android-emulator-container-scripts (KVM paths: AWS bare metal, Azure Dv3/Ev3 nested virt, GCE nested virt; nested = reduced performance): https://hysenlabs.com/projects/google-android-emulator-container-scripts
- Hetzner dedicated pricing (EX44 €39/mo; GEX GPU line from €214/mo + setup; auction from €29/mo): https://www.techguardpicks.com/hetzner-dedicated-server-review-2026-europe-gdpr-data-residency/ and https://cloudfleet.ai/learning/gpu-and-ai-infrastructure/where-to-rent-gpus-in-europe/
- OVHcloud US dedicated storefront (Rise from ~$41/mo; Game from $357/mo): https://eco.us.ovhcloud.com/rise/ and https://us.ovhcloud.com/bare-metal/game/?utm_campaign=bm_7dtd&utm_source=display&utm_medium=display-ad&at_campaign=bm_7dtd&at_source=display&at_medium=display-ad
- AWS EC2 metal on-demand pricing, us-west-2 (c5.metal $4.08/hr; m5.metal $4.608/hr, spot ~$1.0–1.2/hr): https://trucost.cloud/instances/ec2/us-west-2/c5.metal and https://trucost.cloud/instances/ec2/us-west-2/m5.metal
- scrcpy-mcp (agent control via ADB/scrcpy: tap/swipe/long_press/drag_drop, `input draganddrop` API 26+, scrcpy ~5–10 ms input / ~33 ms screenshots vs ADB ~100–300 ms / ~500 ms): https://github.com/juancf/scrcpy-mcp/blob/HEAD/README.md
- Highrise Help Center, "Why Was I Removed, Muted, or Banned from a Room or World in Highrise?" ("exploitation through automation" listed among immediate-ban examples; violations enforceable regardless of who performed the action): https://support.highrise.game/en/articles/11825685-why-was-i-removed-muted-or-banned-from-a-room-or-world-in-highrise
- Highrise Terms of Use (User Terms §2: users "strictly prohibited from permitting anyone else to use their Account"; no mention of emulators anywhere in the terms): https://store.steampowered.com/eula/3474800_eula_0

*Investigation only — no server was rented, nothing was installed, and no account was logged in anywhere.*
