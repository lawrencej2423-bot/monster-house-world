# Highrise Studio Lua API — Ground Truth Research

Researched 2026-11-23 from **official Highrise sources only** (create.highrise.game
docs and API reference, the official `pocketzworld/creator-docs` GitHub repo that
generates those docs, the official Highrise blog, and one official forum post).
Unity's own docs are cited only where the Highrise docs explicitly defer to them.

Context: our builder script fails in the live editor (Unity 6000.0.67f1, Highrise
Studio package com.pz.studio 0.29.15) in three places:

1. `pcall(require, "Placements")` fails for a Module script file sitting in Assets/Scripts.
2. `GameObject.new("BuiltWorld")` returns nil inside pcall.
3. `GameObject.Instantiate(templateGameObject)` returns nil inside pcall.

And `print()` from a Server script does not appear in the Unity Console (there is
a separate "LUA Message Log" window in the editor).

---

## Bottom line up front

| Failure | What the official docs say | Verdict |
|---|---|---|
| `GameObject.Instantiate(...)` | The documented idiom is **`Object.Instantiate(original)`**. `Instantiate` is a method of the **Object** class. The GameObject class's documented method list contains **no** `Instantiate` at all. | **Our call is wrong.** Use `Object.Instantiate(template)`. Calling a non-existent method inside `pcall` produces exactly the observed symptom (error swallowed, result nil). |
| `require("Placements")` on a file in Assets | `require` "Gets a 'Module' typed script by name as a singleton behaviour… **This is equivalent to using Find and GetComponent to retrieve the behaviour**" and returns a `Class.LuaBehaviour`. `GameObject.Find` only finds **active** GameObjects. A guide states "To run the scripts you must register them in the scene" and has you drag the **Module** script onto a Hierarchy object too. | **A bare .lua file in Assets is not enough.** The module must exist as a LuaBehaviour **attached to an (active) GameObject in the scene**. Also, `require` returns the module *behaviour*, and documented modules expose **globals**, not a `return {...}` table — see §2. |
| `GameObject.new("BuiltWorld")` | Documented verbatim: "You can create and destroy GameObjects using the `GameObject.new` and `Object.Destroy` functions", example `local newGameObject = GameObject.new("NewGameObject")`. | **The call itself matches the docs.** No official page found explains a nil/error return or any server-side or Play-mode restriction. Docs are thin here — the real error is being hidden by our `pcall`; call it unprotected once to see it. See §1.3. |
| `print()` not in Unity Console | Official docs repeatedly say `print` outputs "to the console", and Lecture 3 describes the Unity Console as where you "log messages and debug your code". **No official page found documents a separate "LUA Message Log" window.** | Docs and the 0.29.15 editor behaviour disagree / docs are out of date on this point. Nothing in the official docs offers a different Lua logging API (no `Debug.Log` equivalent is documented for Lua). See §4. |

---

## 1. Creating objects at runtime

### 1.1 Cloning / instantiating a template or prefab — documented fact

The official "GameObjects and Components" guide, section "Instantiate a Prefab":

> "To instantiate a prefab, you can use the `Instantiate` function."
>
> ```lua
> --!SerializeField
> local myGameObjectPrefab : GameObject = nil -- Reference to the prefab
> function SpawnNewObject(obj)
>     local newObject = Object.Instantiate(obj)
>     local newObjectTransform = newObject.transform
>     newObjectTransform.localPosition = Vector3.new(0,0,0)
>     ...
> end
> ```

Note the documented pattern end to end: the prefab reference arrives via a
`--!SerializeField` field filled by drag-and-drop in the Inspector, and the clone
is made with **`Object.Instantiate(obj)`** — not `GameObject.Instantiate`, not a
bare global `Instantiate`, and there is no parent argument in the guide's example.
Source: https://create.highrise.game/learn/studio/create/scripting/advanced/gameobjects-and-components

The API reference for the **Object** class lists `Instantiate` overloads whose
parameter sets are: (original); (original, parent); (original, parent,
instantiateInWorldSpace); (original, position, rotation) — in every case
described as: "The 'Instantiate' method clones the object original and returns
the clone." So a parent argument exists in the API, on `Object.Instantiate`.
Source: https://create.highrise.game/learn/studio-api/classes/Object

The API reference for the **GameObject** class lists these methods: AddComponent,
AddScript, CompareTag, Find, FindGameObjectWithTag, FindGameObjectsWithTag,
FindWithTag, GetComponent (and related getters), GetComponentCount, SetActive.
**There is no `Instantiate` in GameObject's documented method list, and no
`GameObject.Instantiate` example anywhere in the official docs found.**
Source: https://create.highrise.game/learn/studio-api/classes/GameObject

### 1.2 Creating a new empty GameObject — documented fact

Same guide, section "Creating and Destroying GameObjects":

> "You can create and destroy GameObjects using the `GameObject.new` and
> `Object.Destroy` functions."
>
> ```lua
> local newGameObject = GameObject.new("NewGameObject")
> newGameObject.name = "NewGameObject"
> Object.Destroy(newGameObject)
> ```

So `GameObject.new("Name")` **is** the documented idiom for a new empty object,
and destruction is `Object.Destroy(obj)` (not `GameObject.Destroy`).
Source: https://create.highrise.game/learn/studio/create/scripting/advanced/gameobjects-and-components

### 1.3 Why did our `GameObject.new` return nil? — docs are thin; honestly open

No official page found documents `GameObject.new` failing, returning nil, being
restricted on Server scripts, or behaving differently in editor Play. The guide
presents it unconditionally. Two honest observations:

- Because our call is wrapped in `pcall`, any Lua error (not just a nil return)
  is indistinguishable from "returned nil". The docs give no way to discriminate;
  the next diagnostic step is to call `GameObject.new("X")` **outside** pcall in a
  throwaway Server script and read the actual error in the LUA Message Log.
- One documented difference between the two failing calls: `GameObject.Instantiate`
  is **not in the API at all** (its failure is explained), while `GameObject.new`
  **is** documented (its failure is not explained by anything found). They should
  not be assumed to share a root cause.

No `scene.Instantiate`, global `Instantiate(...)`, or other creation entry point
is documented in the official sources searched. The only documented creation
calls are `GameObject.new(name)`, `Object.Instantiate(original[, ...])`, and
`Object.Destroy(obj)`.

---

## 2. How `require()` works for Module scripts

### 2.1 The mechanism — documented fact (this is the big one)

The official API source for Globals (`pocketzworld/creator-docs`, the repo behind
create.highrise.game) defines `require` as:

> "Gets a 'Module' typed script by name as a singleton behaviour, giving access
> to the hierarchy it is within. Using the require method to retrieve a module
> will automatically load the singleton instance of the behaviour. **This is
> equivalent to using Find and GetComponent to retrieve the behaviour.**"
>
> Parameter `path` (string): "The script name of the module to load."
> Returns: `Class.LuaBehaviour` — "The module that was loaded."

Source: https://github.com/pocketzworld/creator-docs/blob/main/pages/learn/studio-api/globals.yaml

Consequences that follow directly from documented facts:

- `require` does **not** load a file from the Project/Assets the way standard Lua
  loads a file from disk. It retrieves an already-existing **LuaBehaviour
  instance** — i.e. the Module script **attached to a GameObject in the scene
  hierarchy** — located via the same machinery as `GameObject.Find` +
  `GetComponent`.
- `GameObject.Find` is documented as: "The 'Find' method allows you to search
  for an **active** GameObject by name in the entire scene… Returns the first
  **active** GameObject with the specified name."
  (https://create.highrise.game/learn/studio-api/classes/GameObject)
  So if the object carrying the module is inactive — or the module was never
  dragged into the scene at all — there is no behaviour for `require` to return.
  **A Module .lua file that exists only in Assets/Scripts, never attached to a
  scene object, matches our exact failure.**
- The lookup key is "the script name" — the examples all use the bare script/file
  name with no path and no extension: `require("MathUtils")`,
  `require("ItemsMetaData")`, `require("CollabEmoteController")`,
  `require("ScoreSystem")`. No official page found states folder requirements or
  case-sensitivity rules; the docs are silent on casing, so treat the name as
  needing to match the script name exactly.

### 2.2 Scene registration — documented fact

The official "Changing Characters' Outfits" guide uses a Module script
(`ItemsMetaData`) and then, in "Step 4: Run the Script":

> "To run the scripts you must register them in the scene."
> 1. Right-click on the Hierarchy panel then `CreateEmpty`.
> 2. Give your object a name (e.g. "EquipOutfit").
> 3. Drag the `EquipOutfit` script to the object.
> 4. **Repeat the same steps for the `ItemsMetaData` script.**
>
> "Once you have added the scripts to the scene, you can now select the
> `ItemsMetaData` object and assign the outfit… in the inspector."

Source: https://create.highrise.game/learn/studio/create/characters/outfits

This is consistent with §2.1: the Module script gets a GameObject in the
Hierarchy, and `require` finds that behaviour.

### 2.3 Module shape: globals on a behaviour, NOT a returned table — documented fact

The official Module Scripts page:

> "Module scripts contain reusable functions and variables that can be shared
> across multiple scripts. They are singleton instances, meaning that the same
> instance is shared across all scripts that import it."
>
> "Variables and functions marked local in a module script will not be
> accessible outside the script. To make them accessible, remove the local
> keyword."

Its example module defines **globals** (`mySharedEvent = ...`, `npcName = "NPC1"`,
`function square(num) ... end`) under a `--!Type(Module)` header, and the
importing script uses them as fields on what `require` returned:

> ```lua
> --!Type(Client)
> local MathUtils = require("MathUtils")
> function self:Awake()
>   local result = MathUtils.square(5)
>   MathUtils.printMessage("Hello, World!")
> end
> ```

Source: https://create.highrise.game/learn/studio/create/scripting/script-types/module

The Module page also notes: "module scripts, like client/server scripts run on
both the client and server."

**Implication for our Placements module:** the documented module pattern is
*not* the standard-Lua `return { placements = {...} }` file pattern. `require`
returns a LuaBehaviour whose accessible members are the module script's
**non-local globals**. A data module should therefore expose its data as a
global inside the module script, e.g.:

```lua
--!Type(Module)
PlacementsList = { ... }   -- non-local on purpose: this is the export
```

and consumers read `require("Placements").PlacementsList`. No official example
found shows a Module script using a top-level `return` to export a table; if our
Placements.lua is written that way, that is a second, independent mismatch with
the documented pattern (on top of the missing scene registration in §2.1/§2.2).

The CollabEmoteController API page is a worked example of the same pattern in
the shipped API: "This is a module script that can be required in your Lua
code", used as `local CollabEmoteController = require("CollabEmoteController")`
followed by field access (`CollabEmoteController.ArrivalDetected:Connect(...)`).
Source: https://create.highrise.game/learn/studio-api/scripts/CollabEmoteController

---

## 3. Server script lifecycle

### 3.1 `self:ServerStart()` — documented fact

The API reference for `self` lists the lifecycle methods:

> - **Shared**: Start, Update, LateUpdate, FixedUpdate
> - **Client-Only**: ClientStart, ClientUpdate, ClientLateUpdate, ClientFixedUpdate
> - **Server-Only**: ServerStart, ServerUpdate, ServerLateUpdate, ServerFixedUpdate
> - **Enable/Disable**: OnEnable, OnDisable, OnDestroy (and Client/Server variants)
> - **Physics**: OnTriggerEnter, OnTriggerStay, OnTriggerExit, OnCollisionEnter, …
>
> "Client methods only run on client scripts. Server methods only run on server
> scripts."

And for ServerStart specifically: "Called when the script is first loaded,
SERVER ONLY. Use for server-specific initialization like setting up game state",
with the example:

> ```lua
> --!Type(ClientAndServer)
> function self:ServerStart()
>     print("Server started!")
>     server.PlayerConnected:Connect(function(player) ... end)
> end
> ```

Source: https://create.highrise.game/learn/studio-api/classes/Self

So yes — the syntax is `function self:ServerStart()`, and it runs on Server (and
the server side of ClientAndServer) scripts. The Client-and-Server script-types
page likewise lists `ClientAwake()`/`ServerAwake()`, `ClientStart()`/
`ServerStart()`, `ClientUpdate()`/`ServerUpdate()`, `ClientFixedUpdate()`/
`ServerFixedUpdate()`, and notes "Variables and functions defined outside of
these functions will be shared between the client and server sides."
Source: https://create.highrise.game/learn/studio/create/scripting/script-types/client-and-server

**Docs inconsistency worth knowing:** the LuaBehaviour API page says "Note that
unlike Unity, Highrise does not have an Awake function. Code that you would
typically place in the Awake function is placed within the Lua script outside
of any function, which Highrise will execute immediately when the script
loads", yet multiple official guides use `self:ClientAwake()` /
`self:ServerAwake()` (e.g. the Multiplayer Button example). Both forms appear in
official material; `ServerStart` is the one documented on the `self` API page.
Sources: https://create.highrise.game/learn/studio-api/classes/LuaBehaviour and
https://create.highrise.game/learn/studio/create/examples/components/multiplayer-button

### 3.2 Do attached server scripts run in editor Play? — partially documented

- Lecture 4 (Scripts): "To see your script in action, click the Play button in
  Unity… Make sure to sign in to your Highrise account in Unity. This will
  allow you to enter Play Mode as your avatar."
  Source: https://create.highrise.game/learn/studio/create/beginner-guide/lecture-four/lecture-four-part-four
- The Multiplayer Button example — which contains `ServerAwake` code and
  `FireServer`/`FireAllClients` events — is tested entirely in the editor:
  "Test the Button: Hit play in the Unity editor… Confirm that each client
  prints", with an optional Virtual Player docked via **Highrise > Studio >
  Virtual Player**.
  Source: https://create.highrise.game/learn/studio/create/examples/components/multiplayer-button
- Official forum (Studio updates post, package 0.2.2 era): "Using the *Highrise <
  Windows < Virtual Player* menu, you can spawn a window that acts as a mock
  client that connects to your world when entering play mode in Unity."
  Source: https://createforum.highrise.game/t/highrise-studio-hub-package-0-2-2/862
  *(Official forum, but old — package 0.2.2; treat as historical colour, not
  0.29.15 documentation.)*

What is **not** documented anywhere found: an explicit statement of how the
server side is hosted during editor Play (in-process local server vs. remote),
or any Play-mode restriction on server scripts creating GameObjects. The
examples imply both client and server code run when you press Play in the
editor, but the docs never say so in as many words.

---

## 4. Logging: where does `print()` go?

### Documented fact

Every official mention describes `print` as writing to "the console":

- Client script-types page, annotating its example: "`print`: Outputs messages
  to the console." (The same example shows `print("Client initialized")` inside
  `self:Awake()`.)
  Source: https://create.highrise.game/learn/studio/create/scripting/script-types/client
- Module Scripts page: its example module defines
  `function printMessage(message) print(message) end`, annotated "`printMessage`:
  Function to print a message to the console."
  Source: https://create.highrise.game/learn/studio/create/scripting/script-types/module
- Lecture 3 (Unity layout): "The Console view is where you can see any errors or
  warnings that occur in your project… The Console view displays errors and
  warnings that occur in your project. You can also use it to log messages and
  debug your code."
  Source: https://create.highrise.game/learn/studio/create/beginner-guide/lecture-three
- The official Highrise blog glossary summarises Lecture 3 the same way:
  "Console — The panel for errors, warnings, and debug messages. This is the
  first place to check when something breaks."
  Source: https://highrise.game/blog/highrise-studio-unity-lua-beginner-tutorial-glossary

### What the docs do NOT cover — stated plainly

- **No official page found documents a "LUA Message Log" window**, a separate
  Lua log destination, or any routing of `print()` away from the Unity Console.
  The separate LUA Message Log observed in the 0.29.15 editor is, as far as the
  official web documentation goes, undocumented — the docs appear to lag the
  editor here. Practical consequence: when hunting script output in this editor
  version, check the LUA Message Log first and treat the Unity Console as the
  place for Unity/engine messages; do not conclude a script "never printed"
  from an empty Unity Console.
- **No alternative logging API is documented for Lua** — no `Debug.Log`,
  `Debug.LogWarning`, `warn()`, or `error()`-as-logger appears in the official
  Lua API material searched. `print()` is the only documented script logging
  call. (`typeof` is documented in Globals as a debugging aid: "This is useful
  for debugging and logging". Source:
  https://github.com/pocketzworld/creator-docs/blob/main/pages/learn/studio-api/globals.yaml)

---

## 5. `GameObject.Find` and `Transform:Find` — inactive objects and gotchas

### 5.1 `GameObject.Find` — active only (documented fact)

GameObject API page:

> "The 'Find' method allows you to search for an **active** GameObject by name
> in the entire scene. It is recommended to avoid using this method frequently
> as it can be performance intensive, especially in large scenes… Returns the
> first **active** GameObject with the specified name."

The tag-based finders are documented the same way: `FindWithTag` / 
`FindGameObjectWithTag` "Returns the first active GameObject tagged with the
specified string", and `FindGameObjectsWithTag` "returns all active GameObjects
with the specified tag".
Source: https://create.highrise.game/learn/studio-api/classes/GameObject

This matters twice for us: (a) it is the documented behaviour of the `Find`
half of `require`'s "Find and GetComponent" mechanism (§2.1) — a module on an
inactive object is invisible to it; (b) any builder code using
`GameObject.Find("BuilderTemplates")` will **not** find the templates root if
that root GameObject is inactive.

The Object class page documents the inactive-aware alternatives for *type*
searches: `FindAnyObjectByType` "finds all objects in the scene of the
specified type, **including active and inactive ones**", and a
`FindObjectByType`-family overload taking `includeInactive` (boolean). These
are type-based, not name-based; no name-based inactive-inclusive Find is
documented.
Source: https://create.highrise.game/learn/studio-api/classes/Object

Also documented on the GameObject page: `activeSelf` — "If a GameObject is
inactive, it will not be rendered and will not trigger any of its script
events"; and `SetActive` — "An inactive GameObject will not render in the
scene and its scripts will not run."
Source: https://create.highrise.game/learn/studio-api/classes/GameObject

### 5.2 `Transform:Find` — documented fact + one documented silence

Transform API page:

> "The 'Find' method allows you to search for a child GameObject by its name…
> Parameters: `n` (string) — The name of the child GameObject to find.
> Returns: **The transform of the found child GameObject.**"

And `GetChild(index)` "retrieves a child Transform by index… The child
Transform retrieved from the index", with `childCount` available for iteration.
Source: https://create.highrise.game/learn/studio-api/classes/Transform

Gotchas, stated precisely:

- `Transform:Find` returns a **Transform**, not a GameObject — code that needs
  the object must use the transform's `.gameObject`. (Consistent with the
  guide's component examples, where a Lua script's type identity is its file
  name: "A Lua script's type is its file name", from
  https://create.highrise.game/learn/studio/create/scripting/advanced/gameobjects-and-components —
  relevant when using `GetComponent(YourScriptName)`.)
- The Highrise Transform page does **not** state whether `Transform:Find` sees
  inactive children — unlike `GameObject.Find`, the word "active" does not
  appear in its description. The page defers to Unity's own Transform
  documentation ("To explore more about 'Transform'… the official Unity
  Transform documentation is a great learning material"). In Unity,
  `Transform.Find` is a direct hierarchy lookup (it is not an active-only
  scene search like `GameObject.Find`), but **that specific behaviour is not
  stated in any Highrise source found** — treat "Transform:Find finds inactive
  children" as Unity-documented, Highrise-unconfirmed, and verify empirically
  before relying on it for the inactive-templates pattern.
- Documented performance warning (for `GameObject.Find`, §5.1): avoid frequent
  use in large scenes; the Transform page similarly says of `Transform:Find`:
  "Be aware that this method is not optimal for regular use. If the child
  GameObject needs to be accessed frequently, it's less expensive to get a
  reference to that GameObject during initialization."

---

## 6. Recommended fixes implied by the docs (for the parent agent to apply)

1. **Instantiate:** replace `GameObject.Instantiate(template)` with
   `Object.Instantiate(template)` (optionally `Object.Instantiate(template,
   parentTransform)` per the Object API overloads). Keep the prefab/template
   reference pattern documented: a `--!SerializeField` GameObject field
   assigned in the Inspector is the documented way to hold the template
   reference.
2. **Placements module:** (a) attach the Module script to an **active**
   GameObject in the scene (the outfits guide's "register them in the scene"
   step) so `require`'s Find+GetComponent can locate the singleton behaviour;
   (b) expose the data as a **non-local global** in the module (documented
   module pattern) and read it as a field on the returned behaviour, rather
   than relying on a top-level `return {...}`; (c) keep the `require` argument
   exactly equal to the script name.
3. **`GameObject.new`:** the call matches the docs; run it once outside
   `pcall` to capture the real error before changing anything. If it turns out
   the name-only constructor is the problem in 0.29.15, that is a
   docs-vs-package divergence — no documented alternative constructor form
   exists in the sources searched.
4. **Logging during diagnosis:** read the editor's LUA Message Log for script
   `print` output in this package version; the official docs' "print goes to
   the Console" description does not match the observed 0.29.15 behaviour.

## Sources (all official Highrise / Pocket Worlds)

- GameObjects and Components guide — https://create.highrise.game/learn/studio/create/scripting/advanced/gameobjects-and-components
- Object class API — https://create.highrise.game/learn/studio-api/classes/Object
- GameObject class API — https://create.highrise.game/learn/studio-api/classes/GameObject
- Transform class API — https://create.highrise.game/learn/studio-api/classes/Transform
- Self class API — https://create.highrise.game/learn/studio-api/classes/Self
- LuaBehaviour class API — https://create.highrise.game/learn/studio-api/classes/LuaBehaviour
- Globals API source (creator-docs repo) — https://github.com/pocketzworld/creator-docs/blob/main/pages/learn/studio-api/globals.yaml
- Module Scripts — https://create.highrise.game/learn/studio/create/scripting/script-types/module
- Script Types overview — https://create.highrise.game/learn/studio/create/scripting/script-types/overview
- Client and Server scripts — https://create.highrise.game/learn/studio/create/scripting/script-types/client-and-server
- Client scripts — https://create.highrise.game/learn/studio/create/scripting/script-types/client
- Changing Characters' Outfits (module scene registration) — https://create.highrise.game/learn/studio/create/characters/outfits
- CollabEmoteController (shipped module example) — https://create.highrise.game/learn/studio-api/scripts/CollabEmoteController
- Multiplayer Button example — https://create.highrise.game/learn/studio/create/examples/components/multiplayer-button
- Lecture 3: Creating Your First Project — https://create.highrise.game/learn/studio/create/beginner-guide/lecture-three
- Lecture 4, Part 4: Scripts — https://create.highrise.game/learn/studio/create/beginner-guide/lecture-four/lecture-four-part-four
- Scripting overview — https://create.highrise.game/learn/studio/create/scripting/overview
- Official blog glossary — https://highrise.game/blog/highrise-studio-unity-lua-beginner-tutorial-glossary
- Official forum, Studio Hub + Package 0.2.2 (historical) — https://createforum.highrise.game/t/highrise-studio-hub-package-0-2-2/862
