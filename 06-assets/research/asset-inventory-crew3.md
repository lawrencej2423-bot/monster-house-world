# Asset Source Identification — Monster House Build (Crew 3)

Scope: local records only. No web browsing, no downloads.
Searched: all .md files under `~/workspace/highrise-bot/world-building/`
(especially ASSETS.md, FEASIBILITY.md, STUDIO_SETUP.md,
repo/START_HERE.md, repo/PASS_OFF.md, repo/PASS_OFF.txt,
repo/06-assets/ASSETS_GUIDE.md, repo/06-assets/assets_manifest.json,
ec2-setup/TEMPLATE_STOCKING_LIST.md) and
`~/memory/2026-11-22.md` and `~/memory/2026-11-23.md`.

## Verdict

**NO external, standalone asset website / marketplace / store is named
in the records as the place to get Monster House assets.**

There is no mention anywhere in the searched records of e.g.
Sketchfab, TurboSquid, Free3D, Kenney, OpenGameArt, Poly Haven,
AmbientCG, itch.io, or any other third-party asset site.

The records name exactly two asset sources, neither of which is a
browsable external asset website:

### 1. PRIMARY (the planned source): Highrise Asset Catalog — inside Studio only

- `ASSETS.md:12` — "Everything placed in it comes from the **Highrise
  Asset Catalog inside Studio**, from Unity primitives, or from custom
  assets imported/uploaded by the creator."
- `ASSETS.md:17` — "Costs, where any exist, are inside Studio's Asset Catalog (see §7)."
- `ASSETS.md:23` — Catalog is "Integrated into Unity with the Highrise
  Studio Package; opens below the scene editor, or via **Highrise >
  Studio > Asset Catalog**. Search, browse, filter, download/install,
  and import objects directly into the world."
- `ASSETS.md:27` — Download flow is in-Studio: "select asset →
  **Download** in the Inspector or on the thumbnail → auto-installed
  in the project → drag and drop into the scene."
- `ASSETS.md:34` — Explicit caveat: "**No official page found lists
  the full catalog inventory or individual item names/prices.** The
  catalog is browsed inside Studio, not on the web."
- `ASSETS.md:29` — Documentation for it (not the store itself):
  create.highrise.game, "Guide to Using the Highrise Asset Catalog."
  https://create.highrise.game/learn/studio/create/assets/highrise-catalog
- `repo/06-assets/ASSETS_GUIDE.md:29` — "Open the Asset Catalog inside
  Studio (Highrise → Studio → Asset Catalog), type the terms, and pick
  the closest free low-poly item."
- `repo/06-assets/assets_manifest.json:10` — `"CAT-FREE": "Highrise
  Asset Catalog, free low-poly range (specific price only visible
  inside Studio)"`
- `repo/06-assets/assets_manifest.json:11` — `"CAT-GOLD?": "Asset
  Catalog, may require Gold - check price in Studio before use, never
  buy without the user's OK"`

The one concrete catalog item verified in the records:
- `ASSETS.md:32-33` — a **"Wooden Bench," in the Highrise Assets
  Catalog under "Furniture"** (example in the official Anchor Points guide).

### 2. SECONDARY (mentioned import route only): Unity Asset Store

Named only as an alternative import path, never as the planned
shopping site for this build, and with no specific items, URLs to
listings, or purchases recorded:

- `ASSETS.md:30-31` — "assets can also be imported from the **Unity
  Asset Store** and from `.unitypackage` files / local files."
  Source cited there: create.highrise.game, "Importing Assets"
  overview. https://dev-create.highrise.game/learn/studio/create/assets/overview
- `ASSETS.md:51` — Legend: "`CUSTOM` = custom-uploaded / imported asset
  (Unity Asset Store, local model, or self-made) — see §6"
- `ASSETS.md:142` — "Assets can also simply be imported into the
  project (Unity Asset Store, `.unitypackage`, local files) without
  publishing them."

No Unity Asset Store URL, product name, or download is recorded
anywhere in the searched files or in the 2026-11-22 / 2026-11-23
memory logs.

## Other related mentions (not asset sources)

- **Templates come from Studio Hub, not a website:**
  `ASSETS.md:37` — "Studio Hub → New Project → choose the **Basic
  Template**"; also an Empty template and a Kaiju Template
  (`ASSETS.md:38-40`). Same in `FEASIBILITY.md:43,100` and
  `STUDIO_SETUP.md:64-66`.
- **Actual build method used primitives, not downloaded catalog items:**
  `ec2-setup/TEMPLATE_STOCKING_LIST.md:17-28` lists only 6 primitive
  template keys (UnityThinBox, UnityBox, UnityCylinder, UnityPointLight,
  UnityPrism, UnityCone) covering all 77 facade placements, plus 126
  named templates keyed by placement name — 132 keys total (lines
  155-157 of that file). No external asset is referenced there.
- **PASS_OFF / START_HERE name no asset site at all:**
  grep for asset/catalog/store/template in
  `repo/PASS_OFF.md`, `repo/PASS_OFF.txt`, and `repo/START_HERE.md`
  returns no asset source — only the scene template path
  (`Assets\Template\Scenes\Room.unity`) and unrelated uses of "stored".
- **Memory logs name no asset site:**
  grep for "asset catalog / Unity Asset Store / marketplace /
  Sketchfab / asset site" in `~/memory/2026-11-22.md` and
  `~/memory/2026-11-23.md` returns no asset-source hits (the only
  matches are GitHub-download deploy notes, e.g. 2026-11-23.md:571-572,
  666 — project files, not assets).

## Bottom line for the parent agent

If the user is remembering "a site where we were going to get all the
assets," the records do **not** support a specific external website.
What the records actually plan is:

1. Search/download inside the **Highrise Asset Catalog in Studio**
   (Highrise → Studio → Asset Catalog) — free low-poly first, Gold
   only with the user's OK, primitives fallback for everything; and
2. optionally import from the **Unity Asset Store** / local
   `.unitypackage` files if the catalog route fails — mentioned in
   ASSETS.md only, never acted on in the records.

Any claim of another named asset site would be ungrounded in these files.
