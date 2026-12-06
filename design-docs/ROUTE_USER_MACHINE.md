# Alternative Routes: His Own Machine, and the Emulator Idea

**Question:** Studio Hub is Windows/Mac only, so Jett's Linux cloud VM can't run Highrise Studio/Unity (see `FEASIBILITY.md`). The user said "find another way." This report investigates two alternatives: (1) Studio runs on **the user's own Windows/Mac**, with Jett reaching the project remotely; (2) an **Android emulator on Jett's VM** running the Highrise phone app to decorate a Room in the in-app editor.

**Researched:** 2026-11-22 ~12:40 PST. No installs, no sign-ins, no credentials handled. VM facts re-measured this session (see Route 2).

**One open fact:** on 2026-11-09 a Google security alert showed a "new sign-in on Mac OS" on the user's account. He never confirmed that Mac was his. If he does have a Mac, Route 1 gets much easier — but nothing below assumes it.

---

## Ranked verdict

| Rank | Route | Verdict |
|---|---|---|
| 1 | **1b — His machine runs Studio; project folder synced to Jett (Git or his Google Drive); Jett authors scene/Lua files** | ✅ Feasible, simplest, no remote-access setup. Jett literally writes the world files; he opens/plays/uploads. |
| 2 | **1a — His machine runs Studio + Tailscale; Jett reaches it over his Tailscale network (SSH / file share)** | ✅ Feasible with more setup and approvals. Closer to live access, but Jett's Tailscale client has real limits (below) and driving `hr` over SSH is unproven. |
| 3 | **2 — Android emulator on Jett's VM; decorate a Room in the phone app** | ❌ Not viable on this hardware, and it wouldn't build a World anyway — only manual-style Room decorating, with no automatable interface. Do not pursue. |

Routes 1a and 1b share the same foundation: **he installs Studio Hub on his Windows/Mac, creates the project, and does every sign-in himself** (Unity account/free license, Highrise account in Unity, Upload/Publish). That part is identical to Route B in `FEASIBILITY.md` and is not repeated in detail here. What differs is only how Jett gets his hands on the project.

---

## Route 1a — His machine + Tailscale remote access for Jett

### How it would work
- He installs Tailscale on his Mac/Windows (free personal plan covers a handful of devices) and signs into **his own** Tailscale account.
- Jett's VM joins **his** Tailscale network (his "tailnet") as a client device named `muse`. Joining requires his approval: Jett runs the join command, gets an approval link, shows it to him, and only he approves it. (Checked today: this VM's Tailscale status is currently **"Not connected"** — not joined to any tailnet yet.)
- Once joined, devices on a tailnet can reach each other's services: SSH by machine name, and file sharing (SMB shares, Taildrop/Taildrive) are the standard uses (sources below).

### What Jett's Tailscale access actually is — honest limits (from the Tailscale connector doc)
- Jett's built-in Tailscale client is **client-only**: it makes outgoing TCP connections, accepts none, hosts nothing. Ordinary networking doesn't reach the tailnet — traffic goes through a special proxy (the runtime proxy on port 3130), and SSH/other TCP clients must be pointed through that proxy.
- The upstream `tailscale ssh`, `serve`, `funnel`, and Taildrop CLI commands are **not available** to Jett, and Jett must not install the upstream client. So no Taildrop from Jett's side; file access would be via an SMB share or by copying files over an SSH connection (scp/sftp through the proxy).
- The **first request to each exact address** of his machine needs its own approval (his), which then covers other ports/services at that address for the chosen lifetime. Each new address (name vs IP) is a separate approval.
- Joining/leaving the tailnet also needs his approval each time; if he removes the `muse` device in his Tailscale admin console, access ends.

### What he would need to install/approve — exactly
1. Install Tailscale on his computer from tailscale.com and sign in (his account, his sign-in).
2. Approve Jett's VM joining: Jett shows him the join link; he clicks approve. (Link lasts five days; Jett can re-show it.)
3. Turn on a way in: **Mac** — System Settings → General → Sharing → **Remote Login** (SSH) on. **Windows** — install/enable the **OpenSSH Server** optional feature. Optionally also share the project folder (Mac/Windows file sharing) if he prefers file-share access over SSH.
4. Give Jett a login **without sharing his password**: add Jett's SSH **public key** (this VM's default `~/.ssh/id_ed25519.pub`) to the `authorized_keys` for an account on his machine — ideally a standard (non-admin) account. He can remove that one line any time to revoke access.
5. Approve the first connection request to his machine's tailnet address when Jett connects.

### What Jett could and couldn't do over that connection
- ✅ Read/write the project folder directly (scene `.unity` files, Lua scripts, settings) — no sync lag, no merge conflicts from two copies.
- ✅ Run ordinary terminal commands in that login session (e.g. Git inside the project, listing files).
- ⚠️ **Unproven:** invoking the project's `Library/Highrise/hr` launcher over SSH while Unity is open in his GUI session. `hr` is a command-line launcher and the official guide has an agent run it from a terminal in the project folder — an SSH terminal on the same machine *might* work while his Unity session is open, but this has never been tested and Highrise documents the agent as running locally. Do not promise it; treat it as a bonus experiment after basic file access works.
- ❌ Jett still cannot open Unity's GUI, answer Unity permission dialogs ("the agent can't," per Highrise's own guide), sign in as him, or press Upload/Publish. Play-testing remains his Play button.

### Exact first step (Route 1a)
**He installs Tailscale on his computer and tells Jett "Mac" or "Windows"** (est. ~5 min). Jett then starts the join, shows him the approval link, and walks him through Remote Login/OpenSSH + the public-key step.

---

## Route 1b — His machine + folder sync (Git or Google Drive); Jett authors the files

### How it would work
- He creates the Studio project once (Studio Hub → Basic Template), then puts the project folder somewhere Jett can reach:
  - **Private Git repo (cleanest for code):** Unity projects are routinely shared via Git/GitHub — the standard setup is the official Unity `.gitignore` (which excludes `Library/`, `Temp/`, `Obj/`, `Build/`, `UserSettings/`), "Visible Meta Files" and "Force Text" serialization so scene files are text and mergeable. He creates a **private** repo, pushes the project, and Jett works from a clone.
  - **His Google Drive (zero new accounts):** Jett already has a Google Drive connector on the user's own Google account, so a project folder in his Drive is reachable by Jett with **no new credential sharing at all**. Caveat: Drive sync of a live Unity project is clumsier than Git — the generated `Library/`/`Temp/` folders (multiple GB, thousands of files) must be excluded, and there's no merge protection if both sides edit at once. Workable if edits are turn-based: Jett edits → he downloads/opens → reports back.
- Jett then literally authors the world's files from this VM: scene YAML (object placement = position/rotation entries in the scene file), Lua gameplay scripts, project settings. He reopens/refreshes in Unity, presses Play, screenshots/reports, and Jett iterates. Publishing stays his Upload → Creator Portal → Release → Publish.

### Limits — stated plainly
- Jett **cannot run the `hr` launcher or Unity at all** in this variant (they exist only inside the project on his machine, bound to his open Unity). No play-testing, no scene rendering on Jett's side — iteration is edit → he opens/plays → feedback.
- Hand-editing scene YAML is more error-prone than driving Unity live; scripted/procedural content and Lua gameplay are the strong suit, delicate hand-placed décor the weak one.
- Sync discipline matters: only one side edits at a time; with Git, pull before editing, commit after.

### Exact first step (Route 1b)
**He creates the empty Basic Template project in Studio Hub, then creates a private GitHub repo with the Unity `.gitignore`, pushes the project folder, and sends Jett the repo link** (or, Drive variant: puts the project folder — minus `Library/` and `Temp/` — in a Drive folder and tells Jett its name). Jett needs no password either way: Git access via the repo he controls, Drive via his own connected account.

---

## Route 2 — Android emulator on Jett's VM, decorate a Room in the phone app

**Verdict: ❌ Not viable — on this hardware, for this app, and for this goal. Three independent reasons, any one of which is enough:**

### 1. The hardware can't run an emulator (measured today, 2026-11-22 ~12:40 PST)
- **No `/dev/kvm`** and **zero vmx/svm flags** in `/proc/cpuinfo` — no hardware virtualization at all. Every source agrees this is the dividing line: with KVM the Android emulator boots in ~30 seconds on an 8 vCPU/16 GB cloud box; without it, the emulator "falls back to software emulation, which is too slow to use" (Sandboxer guide), and a 64-bit host with virtualization is listed as a prerequisite because software mode is "slowly enough to be impractical for real work" (QEMU/AVD walkthrough). This VM has neither KVM nor the specs of the boxes where it works: **~1.5 shared CPUs** (runtime allocation), **7.7 GiB RAM total with under 1 GiB free** at check time, **no GPU and no `/dev/dri`** (3D would fall to SwiftShader software rendering), and the host had been **up 8 minutes** — the same reboot cycle that killed both bots would kill any long emulator session.
- The lighter alternative, **Waydroid**, is a container that needs a **Wayland desktop session** and kernel `binder` support — this VM is itself a container with no desktop session, so that path is also closed. Anbox is archived/discontinued.
- The popular gaming emulators that advertise Highrise on PC (**MEmu, MuMu**) are **Windows/Mac programs** requiring hardware virtualization (VT) and ~4 GB+ RAM — they don't run on this Linux VM either.

### 2. Emulator login for Highrise is unproven and carries account risk
- No official Highrise source was found that blesses emulator use. The only "Highrise on emulator" material is marketing from emulator vendors (MEmu/MuMu) aimed at personal Windows PCs — not evidence Pocket Worlds supports or allows it, and not evidence about this setup.
- The Highrise app is distributed through Google Play with Play services/device-integrity expectations; uncertified/emulated devices are a known failure class for Play-distributed games generally (Waydroid's own ecosystem warns some apps check certification). Whether LJAAYY could even log in — and whether logging a valued account in from an emulated device risks flags — is **unknown**, and the downside (his main account) is asymmetric. Jett will not experiment with his account login, and no credentials were or would be handled for this.

### 3. Even if it ran, it doesn't achieve the goal
- The phone app's room editor is a **touch GUI**: tap pencil icon → drag furniture from a bottom menu → Save (Highrise Help Center, "How Do I Design My Room and Add More Furniture?"). There is **no API, scripting, or file interface** for room decoration — the bot API Jett already uses cannot create or edit rooms/worlds (confirmed in `FEASIBILITY.md`, Route C). "Automating" it would mean fragile screen-tap automation (adb taps on a software-rendered, reboot-prone emulator), which is not a build tool.
- And the output would be a decorated **Room**, not a **World** — no Lua gameplay, no Studio assets, none of what the user asked Jett to design and build.

### Exact first step (Route 2)
**None — not recommended.** If the user insists on testing despite this, the only safe first step is a throwaway feasibility test with **no account login**: boot an emulator image headless and measure whether it reaches the Android home screen at all. Expected result on this hardware: impractical or non-booting. Do not log his Highrise account into any emulator as part of a test.

---

## Bottom line for the parent agent

Push **Route 1b first** (least setup, no new approvals, Jett writing real world files within one short setup by the user), with **Route 1a** as the upgrade if he wants Jett to have live folder access to his machine (and possibly test `hr` over SSH). Both start with the same unavoidable step: **he installs Studio Hub on a Windows/Mac and creates the project** — if he confirms the Mac from that Nov 9 sign-in alert is his, that's the machine. Route 2 should be reported as checked and ruled out, with the KVM/hardware facts above.

## Sources
- Tailscale connector doc (Jett's client capabilities and limits): `/opt/hatch/connectors/tailscale/CONNECTOR.md`
- Tailscale in practice — SSH by hostname, Taildrop, Tailscale SSH, SMB-over-tailnet: https://taylorarndt.substack.com/p/you-should-be-using-tailscale ; https://londonblog.london.li/en/2026/tailscale-le-reseau-prive-qui-relie-tous-vos-appareils.html ; https://www.labthrift.com/guides/open-share-from-away
- Feasibility baseline (Studio Hub Windows/Mac only, AI-agent path, VM specs): `~/workspace/highrise-bot/world-building/FEASIBILITY.md`
- Android emulator in a cloud VM (KVM required; software fallback "too slow to use"; working reference box 8 vCPU/16 GB): https://sandboxer.com/guides/run-the-android-emulator-in-a-cloud-vm
- Android emulator prerequisites (virtualization required; ≥8 GB RAM guidance; SwiftShader software GPU): https://codezup.com/custom-android-emulator-qemu-android-studio/
- Linux Android options (Waydroid = Wayland container, uncertified-device caveat; Anbox discontinued): https://www.androidhire.com/best-android-emulator-for-linux
- Highrise on PC emulators (vendor marketing; Windows/Mac; VT + RAM requirements): https://www.memuplay.com/how-to-play-com.pz.life.android-on-pc.html ; https://www.mumuplayer.com/games/highrise-on-pc.html
- Highrise Help Center — room decorating is an in-app touch editor (pencil icon, drag-and-drop, Save): https://support.highrise.game/en/articles/8043385-how-do-i-design-my-room-and-add-more-furniture (via search result summary)
- Unity + Git collaboration (standard .gitignore, Visible Meta Files, Force Text): https://learn.unity.com/course/collaborate-with-github-desktop/tutorial/connect-a-unity-project-to-github-desktop ; https://github.com/github/gitignore/blob/master/Unity.gitignore (referenced)
- This VM: `ls /dev/kvm`, `ls /dev/dri`, `egrep -c '(vmx|svm)' /proc/cpuinfo` (= 0), `nproc`, `free -h`, `uptime` (8 min), `/opt/hatch/bin/tailscale status` ("Not connected") — run 2026-11-22 ~12:40 PST.
