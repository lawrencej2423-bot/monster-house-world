# PHONE ROUTE 9 — Community / AI-Agent Workflows: How Much of a Highrise World Is Text an Agent Can Write Without Unity?

**Question:** Is there a community/AI-agent workflow (Rosie plugin, public Studio projects, Claude Code/Codex setups) where an agent on a plain Linux server authors most of a Highrise world as *text files* — no Unity running — and a Studio machine is only needed at the end for Play/Upload?
**Researched:** 2026-11-22. Companion to `../FEASIBILITY.md` (Route B2 in that file is this route; this file is the deep dive on the text-authoring half).
**Method note:** GitHub's repo page for StudioProjects failed to load from this environment (network error on direct fetch), so repo internals below rest on that repo's own indexed `ABOUT_HIGHRISE_STUDIO.md` and search-indexed snippets, not a hand-verified file listing. Everything else is from pages fetched in full.

---

## Short answer

**Yes — partially, and the split is sharp:**

- **100% of the code is text.** Every Lua script (`.lua`), all UI (`.uxml` / `.uss`), ScriptableObject *data*, project settings, package manifests, and the agent-instruction files (`CLAUDE.md` / `AGENTS.md` / `.claude/`) are plain text an agent on Linux can write from scratch, blind, with high confidence.
- **Scenes and prefabs are also text — Unity YAML — but they are the dangerous kind of text.** A `.unity` scene or `.prefab` file (under Unity's Force Text serialization, the default for new projects) literally contains every GameObject, its Transform (position/rotation/scale), its components, and its serialized fields, cross-referenced by GUID + fileID. An agent *can* clone and modify existing object blocks in that YAML. Authoring new scene/prefab YAML from a blank page, or wiring references to assets whose GUIDs it has never seen, is where projects silently corrupt.
- **The winning pattern is not "hand-write the scene." It is "hand-write a builder."** Highrise's Lua API can create GameObjects, add components, and instantiate prefabs/scenes *at runtime* (`GameObject.new`, `AddComponent`, `Object.Instantiate`, `scene.Instantiate`). So the agent writes one text Lua script that procedurally builds the world when the world starts, plus small, careful YAML edits to hook that script into an existing template scene. That moves most "placement" (positions, counts, layout) into Lua code — text the agent fully controls.
- **Rosie does not remove the Unity requirement.** Rosie is Pocket Worlds' own Claude Code plugin and it is real and now public-facing — but its own setup guide starts with "get the latest Studio Hub" and adds Rosie to a project *through Studio Hub*; it edits scenes through the Studio editor, like a human. It is an accelerator on a Studio machine, not a headless path.
- **The official `hr` launcher is not headless either.** Highrise's AI-agent guide states the commands "only work while the project is open in Unity." No documented headless/CLI scene-building mode was found anywhere (official docs, forum, or community repos).

**Bottom line for Faceless:** an agent on this Linux server can realistically author **~80–90% of a script-driven world** (gameplay, UI, data, procedural layout) as text, and **~30–50% of a décor-heavy, hand-placed world**, starting from a real template project created once on a Studio machine. The Studio machine is still required — but only as a *finishing* machine: open project → let Unity import/validate → Play → Upload. It is not required as the *authoring* machine.

---

## 1. Rosie — what it is, and why it doesn't unlock headless

Sources:
- Pocket Worlds (Notion), "Rosie: the AI agent for Highrise Studio" — https://pocketworlds.notion.site/Rosie-the-AI-agent-for-Highrise-Studio-2c0df96d6c1e8023baf8f8d1b56571c4 (fetched in full)
- Highrise news, "Our Staff Game Jam: Meet Rosie!" — https://highrise.game/news/our-staff-game-jam-meet-rosie-2963
- Pocket Labs blog, "Introducing Rosie, the AI agent that builds Highrise worlds" (2026-03-06) — https://www.pocketlabs.ai/blog/introducing-rosie-the-ai-agent-that-builds-highrise-worlds

Facts:
- Rosie is **a Claude Code plugin built in-house by Pocket Worlds' World team**. It "lets you work with an AI that understands the unique moving parts of a Studio project (Lua components, UI, networking, Unity editor workflows)" — writing code, **editing scenes, creating objects**.
- Timeline: internal tool → staff game jam post said "not publicly available – YET… coming in the next few weeks" → Pocket Labs (Mar 2026) says alpha-released to the community in February, with the claim "**Rosie writes 95% of the code** powering these worlds" for their event worlds.
- **Setup (from the official Notion guide):** (1) pick an agent backend — **Claude Code (default) or OpenAI Codex; an account with one of them is mandatory** ("There is not yet a way to use Rosie without one of these accounts"); (2) **get the latest Studio Hub**; (3) add Rosie to a project via Studio Hub → project "…" menu → "Modify…".
- Pocket Labs is explicit about *how* Rosie works: the Studio editor "was designed for humans," so Rosie ships "tools that allow her to design and test worlds in the editor just like a human can," plus "computer-use capabilities." Creators "work with Rosie right in the Highrise Studio editor and watch."

**Verdict on Rosie for this route:** Rosie proves Pocket Worlds endorses agent-authored worlds, and its skill/knowledge pack is exactly what a text-authoring agent needs — but Rosie itself is welded to a Studio Hub + Unity installation. There is **no documented way to run Rosie, or its scene-editing tools, on a headless Linux box**. Its value to Route 9 is indirect: the public StudioProjects repo (next section) shows the *shape* of a Rosie-ready project — `.claude/` docs + creator-docs — which a Linux agent can replicate and write against without Rosie installed.

## 2. StudioProjects by NautisShadrick — a real, public, Git-hosted Studio project

Source: https://github.com/nautisshadrick/studioprojects — specifically `KitePark/.claude/ABOUT_HIGHRISE_STUDIO.md`:
https://github.com/nautisshadrick/studioprojects/blob/HEAD/KitePark/.claude/ABOUT_HIGHRISE_STUDIO.md
(NautisShadrick also appears answering Studio questions on the official creator forum, e.g. https://createforum.highrise.game/t/how-to-edit-player-parameters/1068)

What the project's own agent guide (`ABOUT_HIGHRISE_STUDIO.md`, indexed in full by search) establishes:

- "This is a *Highrise Studio* project, which defines a *world* that can be built and uploaded to *Highrise*." — i.e., **a complete world project lives in a Git repo as files.** That alone proves the sync-and-author-as-text workflow is something real creators already do. (Highrise's own Lecture 3 tells students: "We highly suggest uploading your project to GitHub… to keep track of your changes and collaborate" — https://create.highrise.game/learn/studio/create/beginner-guide/lecture-three)
- It instructs agents: "**USE THE SKILLS IN THE `rosie` PLUGIN**… Your plan for solving the user's request should use at least one skill from the `rosie` plugin" — confirming Rosie distributes as project-level Claude Code skills, and that the API knowledge an agent needs ships *inside the project* as text: "The Highrise Studio API… is documented in the `creator-docs` repository, which is available in this project under `.claude/creator-docs`."
- Documented project structure:
  ```
  <project-root>/
  ├── .claude/           # Claude Code settings and documentation (incl. creator-docs)
  ├── Assets/            # Unity assets for the project
  │   ├── Scripts/       # Lua scripts for the project
  │   └── ...
  ├── Packages/          # Unity packages for the project
  └── ...                # Other files and directories
  ```
- Key architectural facts from the same file: objects are GameObjects + components from three sources (core Unity components like `Transform`/`Collider`; exported Highrise internals like `Character`/`Anchor`; Lua component scripts). "**You will not be writing C#**" — all authoring is Lua + serialized scene data. Lua scripts are typed by a header tag (`--!Type(Client)`, `--!Type(Server)`, `--!Type(Module)`, `--!Type(UI)` + companion `.uxml`/`.uss`, etc.), and a script only runs if it is **attached to a GameObject in a scene** — the one wiring step that lives in scene YAML, not in the `.lua` file itself.

**What this means for Route 9:** the *starting material* problem is solved by the community, not by Studio Hub alone: clone a real project (this one, or a Hub template exported once and committed), and the Linux agent inherits a valid scene, valid GUIDs, the creator-docs, and the agent instructions — everything it needs to author against real references instead of inventing them.

## 3. The official AI-agent guide — `hr` is a Unity-session tool, not a CLI builder

Source (fetched in full): Highrise, "Build a World with an AI Agent" — https://production-create.highrise.game/learn/studio/basics/build-with-an-ai-agent

- "AI coding agents such as Claude Code and Codex can build your world from a description, **working in a Highrise Studio project you have open in Unity**."
- On project open, Studio adds `CLAUDE.md` and `AGENTS.md` to the project folder — the agent's instructions are, themselves, text files in the repo.
- The agent uses the project launcher `Library/Highrise/hr`: runs `Library/Highrise/hr hr_guide` first (a documentation dump — that part is just text and *could* be read anywhere the project files exist), then "uses Highrise Studio's commands to **edit scenes, write Lua scripts, and play-test** the world in Unity."
- Hard limit, verbatim: "**Highrise Studio's commands only work while the project is open in Unity.** If Unity is closed, the agent runs `Library/Highrise/hr open` to open it." And: "If Unity asks for permission or shows a dialog, answer it: the agent can't."

**Searches for a headless mode** (hr subcommands for batch scene builds, Unity `-batchmode` usage in Highrise docs/forum, CLI scene generation) **found nothing documented**. Generic Unity does support `-batchmode -executeMethod` editor scripts, but (a) that still requires a Unity Editor install — Windows/Mac for the Highrise-pinned setup per `../FEASIBILITY.md`, and the Studio Package is delivered through Hub; (b) Highrise documents no batchmode build/upload flow; (c) Upload/sign-in remain GUI account steps. Treat headless-hr as **does not exist in any source found**, not as "unexplored."

## 4. The key question — how much of a world lives in text, file by file

| Project content | File(s) | Text? | Agent can author without Unity? |
|---|---|---|---|
| Gameplay logic, networking, NPC/game rules | `Assets/**/*.lua` | ✅ plain Lua | ✅ **Fully, from scratch.** Typed by `--!Type(...)` header; documented API (see §5). The safest, highest-value layer. |
| UI screens/HUD | `*.uxml`, `*.uss` + `--!Type(UI)` Lua | ✅ XML/CSS-like text | ✅ Fully. |
| Reusable data (item tables, configs) | `--!Type(ScriptableObject)` Lua + `.asset` data files | Lua ✅; `.asset` is YAML ⚠️ | ✅ Lua side fully; data `.asset` YAML is simple scalar YAML but GUID/fileID discipline applies (see risks). |
| Agent instructions & API docs | `CLAUDE.md`, `AGENTS.md`, `.claude/**` (incl. `creator-docs`) | ✅ Markdown | ✅ Fully — and this is how the agent teaches itself the API offline. |
| Package list, project settings | `Packages/manifest.json`, `ProjectSettings/*.asset` | ✅ JSON / YAML text | ⚠️ Mostly — safe for known keys; don't hand-invent settings. |
| **Scene contents: every object, position, rotation, scale, component list, serialized field values** | `Assets/**/*.unity` | ✅ **YAML, if Force Text** (default for new Unity projects) | ⚠️ **Modify/clone: yes, with discipline. Create from blank: no** (see §6). |
| **Prefabs: reusable object hierarchies** | `Assets/**/*.prefab` | ✅ same YAML dialect | ⚠️ Same as scenes; prefab *instances* inside scenes are `PrefabInstance` blocks + override lists — the most intricate YAML in the format. |
| Asset identity / cross-references | `*.meta` (one per asset, holds the GUID) | ✅ tiny text files | ⚠️ Can create for *new text assets it adds* (mint a GUID, write the `.meta`); must never renumber existing ones. |
| Models, textures, audio, catalog imports | `.fbx`, `.png`, `.wav`, Asset Catalog downloads | ❌ binary / not in repo until imported in Unity | ❌ Cannot fetch Asset Catalog items or import binaries headlessly; can only *reference* assets already in the project by their known GUIDs. |

**So, concretely, what "placement" looks like as text:** in a Force-Text `.unity` file, a placed chair is a GameObject document (`--- !u!1 &<fileID>`) with a name, a component list, and a Transform document (`--- !u!4 &<fileID>`) carrying `m_LocalPosition: {x: …, y: …, z: …}`, rotation and scale; a prefabbed chair is instead a `PrefabInstance` document whose `m_SourcePrefab` is `{fileID: 100100000, guid: <prefab-guid>, type: 3}` plus an `m_Modification` list of per-property overrides (position among them). Unity's own docs describe this YAML as useful to "resolve merge conflicts… inspect files produced by an automated build, or work with Unity assets from scripts that run outside the Editor" — i.e., text-level work is a recognized practice, within limits (https://docs.unity.com/en-us/engine/6000.6/manual/working-with-scenes/text-scene-format/yaml-prefab-serialization).

## 5. The runtime-builder pattern — the strongest headless strategy

Highrise's documented Lua API lets a script build the world *when it runs*, which converts scene placement into code:

Sources: Studio API `Scene` class — https://create.highrise.game/learn/studio-api/classes/Scene ; "GameObjects and Components" — https://create.highrise.game/learn/studio/create/scripting/advanced/gameobjects-and-components

- `GameObject.new("Name")` — creates a GameObject at runtime; `Object.Destroy` removes one.
- `self.gameObject:AddComponent(TapHandler)` / `GetComponent(...)` — components (built-in or the agent's own Lua scripts; "a Lua script's type is its file name") can be attached **from code**, no Inspector needed.
- `Object.Instantiate(prefab)` + setting `transform.localPosition / localEulerAngles / localScale` — places prefab copies at exact coordinates from code.
- `scene.Instantiate(scenePrefab, Vector3.new(x,y,z), Vector3.new(rx,ry,rz), player)` (server-side) — stamps whole sub-scenes at positions, e.g. a personal area per player.
- Serialized prefab references use `--!SerializeField local myPrefab : GameObject = nil` — in the editor a human drags the prefab onto the field; **in text, that same field is a `{fileID, guid, type}` entry in the scene YAML**, so an agent that knows the prefab's GUID (because the prefab already exists in the cloned project) can wire it without the Inspector.

**Pattern:** agent writes `WorldBuilder.lua` (`--!Type(Server)` or Module) containing the whole layout as data — arrays of {prefab, position, rotation} for tables, chairs, stage, spawn, etc. (exactly the grid already specified in `../DESIGN.md`) — and instantiates them on start. The only editor-shaped tasks left are: (1) the builder script must be attached to one GameObject in the scene and its prefab fields wired — a *small, cloneable* YAML edit against an existing template scene, or a 30-second drag-and-drop by the user on the Studio machine; (2) the prefabs it stamps must already exist in the project (template/community prefabs) — the agent cannot mint new catalog furniture headlessly.

**Honest caveats:** `GameObject.new` creates an *empty* object; how far Lua can go adding renderable mesh/material components from code (vs. instantiating existing prefabs) is **not documented in the sources found** — the documented, reliable unit of runtime construction is the **prefab/scene instantiation**, not raw geometry. Worlds whose look depends on unique hand-modelled scenery still need editor work; worlds built from repeated prefab pieces (rooms, parks, race courses, casino floors) fit this pattern well. Runtime-built objects also re-build on every world start rather than being baked into the scene — fine for layout, wrong tool for terrain sculpting.

## 6. The risks — why "just edit the YAML" is the known failure mode

Independent Unity/AI-agent sources are unusually blunt about this, and they all say the same thing:

- Unity scene/prefab/ScriptableObject files "**aren't meant to be edited as text at all**… These files reference each other by GUID and file ID, not by name or path… None of this is designed to be hand-edited, and Unity's own manual is explicit that these are internal formats intended to be written by the Editor's serializer." An agent editing naively produces YAML that "either breaks a GUID reference (an object that silently becomes `None`) or… a file the Editor can no longer parse at all." — https://thepromptshelf.dev/blog/claude-code-unity-guide-2026/
- "**Never edit `.unity` files as raw text.** Unity scene files are either binary or YAML with implicit object reference hashes. Hand-editing introduces orphaned file references, broken prefab links, and merge conflicts… Always make scene changes through the Editor or through `EditorSceneManager` + `GameObject` APIs in an editor script." — Hades Claude Code plugin, scene-authoring skill: https://github.com/thearcforge/hades/blob/HEAD/ClaudeCodePlugin/skills/scene-authoring/SKILL.md
- Even the pro-hand-editing skill ("unity-yaml-editing") frames YAML edits as "**last resort**, not a shortcut," reserved for compile failures, `.meta`/GUID repair, hidden settings, and merge conflicts — https://www.skillsdirectory.com/skills/gabrielmoreira-yaml-editing

**Safe-edit rules that follow from the format** (for any agent attempting Route 9):
1. Only edit YAML in a project that is **under Git**, one small change per commit, so a bad serialization is one revert away.
2. **Clone, don't create:** duplicate an existing GameObject/PrefabInstance block wholesale; change only name + Transform values + scalar serialized fields; mint fresh, unused fileIDs for the clones; keep the GameObject↔component lists and Transform parent/children links consistent in *both* directions.
3. Never edit, move, or renumber an existing `.meta` GUID; never "fix" a reference by guessing a GUID — a GUID the agent hasn't read from the project's own files does not exist for it.
4. Prefab *variants* and nested-prefab override blocks (`m_Modification` target entries keyed by source fileID+guid): read-and-tweak values only; do not author new ones from scratch.
5. Every YAML change is **unverified until Unity opens the project** — the Studio-machine step (open → console clean → Play) is the compiler for this route. Budget one fix-up loop.

## 7. Verdict — Route 9, scored

| Layer of the world | Text-authorable on Linux? | Confidence |
|---|---|---|
| All Lua gameplay/scripts | ✅ Yes, from scratch | High — plain files, documented API, creator-docs ship in-project |
| UI (UXML/USS + UI Lua) | ✅ Yes | High |
| Data/config (ScriptableObject Lua, settings, manifests) | ✅ Yes | High–medium |
| Layout/placement via a runtime builder script (§5) | ✅ Yes, for prefab-based layouts | Medium-high — documented APIs; one scene hookup needed |
| Scene YAML edits (clone/move/resize existing objects, tweak fields) | ⚠️ Yes, carefully | Medium — format is text but brittle; Git + small steps mandatory |
| New prefabs / new scenes from blank YAML | ❌ No (not responsibly) | — Corruption-prone; editor/Rosie/`hr` territory |
| New catalog/binary assets (models, textures, audio) | ❌ No | — Import is an in-Unity, signed-in-catalog action |
| Play-test, validation, Upload/Publish | ❌ No | — Studio machine + user's Highrise sign-in (per `../FEASIBILITY.md`) |

**Estimated coverage:** script-driven world (coin race, kite park, casino floor from repeated pieces): **~80–90% authored as text on the Linux server.** Décor-heavy bespoke world: **~30–50%**, with the rest finished in the editor (ideally by Rosie/`hr` on the Studio machine, driven by the same design docs).

**Recommended shape of the route:**
1. Get ONE valid project tree onto GitHub (Hub template created once on any Windows/Mac, or clone a community project like StudioProjects) — the user does this once, signed in as himself; it can be *sent* to him as a zip/repo and opened on the Studio machine only when finishing.
2. Linux agent authors everything in §7's ✅ rows directly in the repo: Lua, UI, data, the runtime builder, plus conservative scene-YAML clones where needed.
3. Studio machine (user's, ~minutes per iteration): pull → open in Unity → fix nothing unless the console objects → Play → Upload → Creator Portal Publish.
4. If a Studio machine session is available for longer, run Rosie or the official `hr` agent flow *there* for the ❌ rows (new prefabs, hero décor) — the two workflows compose; they write to the same text files.

**What was NOT found** (searched: official docs, creator forum, GitHub, Pocket Worlds/Pocket Labs posts): any headless Highrise scene-builder, any CLI/`hr` batch mode, any Rosie-without-Studio-Hub mode, any community tool that generates valid `.unity`/`.prefab` YAML from a higher-level spec for Highrise specifically. (Generic Unity has editor-script/MCP approaches — e.g. the Hades plugin above — but all of them still drive a running Editor.) If one appears, it will most likely surface in the Highrise Create forum (https://createforum.highrise.game) or the Highrise Create Discord linked from the Rosie/game-jam posts.

## Sources
- Highrise — Build a World with an AI Agent: https://production-create.highrise.game/learn/studio/basics/build-with-an-ai-agent
- Pocket Worlds — Rosie (Notion guide): https://pocketworlds.notion.site/Rosie-the-AI-agent-for-Highrise-Studio-2c0df96d6c1e8023baf8f8d1b56571c4
- Highrise News — Our Staff Game Jam: Meet Rosie!: https://highrise.game/news/our-staff-game-jam-meet-rosie-2963
- Pocket Labs — Introducing Rosie: https://www.pocketlabs.ai/blog/introducing-rosie-the-ai-agent-that-builds-highrise-worlds
- NautisShadrick — StudioProjects (KitePark agent guide): https://github.com/nautisshadrick/studioprojects/blob/HEAD/KitePark/.claude/ABOUT_HIGHRISE_STUDIO.md
- Highrise Create Forum — How to edit player parameters? (WorldScene/HumanoidCharacter prefabs, Kaiju template): https://createforum.highrise.game/t/how-to-edit-player-parameters/1068
- Highrise — Lecture 3: Creating Your First Project (GitHub recommendation): https://create.highrise.game/learn/studio/create/beginner-guide/lecture-three
- Highrise Studio API — Scene class: https://create.highrise.game/learn/studio-api/classes/Scene
- Highrise — GameObjects and Components (GameObject.new, AddComponent, Object.Instantiate): https://create.highrise.game/learn/studio/create/scripting/advanced/gameobjects-and-components
- Highrise — Code Organization (Lua/UXML/USS layout): https://create.highrise.game/learn/studio/create/scripting/lua/best-practices/code-organization
- Unity Docs — YAML serialization of prefabs: https://docs.unity.com/en-us/engine/6000.6/manual/working-with-scenes/text-scene-format/yaml-prefab-serialization
- The Prompt Shelf — Claude Code for Unity: .meta Files and the Scene YAML Trap: https://thepromptshelf.dev/blog/claude-code-unity-guide-2026/
- Hades (Claude Code plugin) — scene-authoring skill: https://github.com/thearcforge/hades/blob/HEAD/ClaudeCodePlugin/skills/scene-authoring/SKILL.md
- Skills Directory — unity-yaml-editing (last-resort YAML rules): https://www.skillsdirectory.com/skills/gabrielmoreira-yaml-editing
- Companion: `../FEASIBILITY.md`, `../DESIGN.md`, `../SCRIPTS.md`, `../STUDIO_SETUP.md`
