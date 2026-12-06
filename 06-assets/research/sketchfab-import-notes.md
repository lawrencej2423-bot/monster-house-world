# Sketchfab → Highrise Studio / Unity 6000 — Import Feasibility Notes

Research only (public web, no login, no downloads, no account created, no purchases).
Researched 2026-12-05 (PST) for the Monster House world build.
Project context: Highrise Studio project "MonsterHouse" in Unity 6000.0.67f1 on the EC2 box.

## Verdict up front

Feasible, with one format rule: **prefer FBX (the model's "original format" when it is FBX), fall back to OBJ, and treat GLB/glTF as a convert-first format.** Unity reads FBX and OBJ natively; it does NOT read glTF/GLB natively — GLB needs an importer package or a Blender conversion to FBX. Highrise Studio's own docs confirm custom/external models can be imported into a world project, so there is no platform blocker on using Sketchfab models — the blockers are per-model download availability, license, and poly/texture weight.

---

## 1. How Sketchfab free downloads work

- **Not every model is downloadable.** The creator chooses whether a model is downloadable. If there is no Download button on the model page, it is view-only — do not use third-party rippers/downloaders (terms violation and possible copyright issue); pick a different model or ask the creator.
- **Find downloadable ones with the search filter.** Sketchfab Help (Store-closed article): "You can still find free models to download by turning on the Downloadable filter in Sketchfab search."
- **Account needed: yes, a (free) Sketchfab account.** Sketchfab's Download API guidelines state "Downloading models requires users to be authenticated with a Sketchfab account," and multiple current guides describe the flow as sign in → open model → Download. Browsing/viewing is free without downloading; the download itself should be planned as a signed-in step by the account holder. No paid plan is needed for free downloadable models. (No account was created for this research.)
- **The Sketchfab Store is closed.** Paid model trading moved to Epic's Fab marketplace. For this project that is good news: stick to the free downloadable (Creative Commons) side of Sketchfab and do not buy anything.
- **Formats offered per downloadable model** (Sketchfab Help "glTF, GLB, and USDZ"):
  - **Original format** — whatever the creator uploaded (commonly FBX, OBJ, BLEND, etc.). Most faithful to the source.
  - **glTF (ZIP)** — auto-converted: `scene.gltf` + `scene.bin` + a `textures/` folder. Keep the file names/relative paths together or references break.
  - **GLB** — binary glTF: mesh + materials + textures bundled in one file. Sketchfab generates several GLB versions at different maximum texture resolutions when the source textures are large — pick a lower texture resolution for a mobile-facing world.
  - **USDZ** — auto-converted from the glTF, made for Apple AR Quick Look. **Not useful for Unity/Highrise** — skip it.
  - Some models also list STL etc.; STL is a 3D-printing format with no materials — not useful here.
- **Download flow:** sign in → model page → Download → read the license shown in the download window (it includes a ready-to-copy attribution line) → pick format → save/extract ZIP keeping all files together.

## 2. Licenses — what to watch for

Every free downloadable Sketchfab model carries a Creative Commons license chosen by the uploader (Sketchfab Help, "Crediting users for 3D model downloads"). The license on the model page / in the download window is the one that governs, and it stays in force even if the author later changes it.

| License | Use it? | Why |
|---|---|---|
| **CC0** | ✅ Best | Public-domain dedication. No attribution required, commercial use and modification allowed. |
| **CC BY** | ✅ Yes, with credit | Attribution required. Sketchfab supplies the exact credit line in the download popup (e.g. "This work is based on [Model] by [creator] licensed under CC BY 4.0"). Copy it at download time and keep it with the asset / in the world credits. |
| **CC BY-SA** | ⚠️ Caution | Attribution + derivatives must be shared under the same license (ShareAlike). Usable, but the share-alike obligation follows modified versions — flag it before shipping. |
| **CC BY-NC** (and BY-NC-SA / BY-NC-ND) | ❌ Avoid | NonCommercial only. A published Highrise world with any Gold/monetisation angle makes "non-commercial" risky — do not build on NC assets. |
| **CC BY-ND** (and BY-NC-ND) | ❌ Avoid | No Derivatives — the model cannot be altered. Rescaling, re-texturing, splitting, or optimising a model for the world is exactly the kind of modification ND forbids. |
| **Standard license** | ✅ Yes | Per Sketchfab Help, no creator credit is required for Standard-license downloads. (This was the old Store license; the Store is now closed.) |

Practical rule for this project: **filter to CC0 and CC BY only, save the attribution line for every CC BY model at download time, and keep a credits list in the project.** Attribution is required for every CC variant except CC0.

## 3. Getting a Sketchfab model into Unity 6000 / Highrise Studio

### Does Highrise Studio accept custom imported models? Yes — documented.

- Highrise Create, "Importing Assets" (dev-create.highrise.game/learn/studio/create/assets/overview):
  - **External Sources:** "assets can be sourced from external platforms… Download Assets → Import into Unity → Organize Assets → Apply Materials → Optimize: Ensure assets are optimized for real-time performance."
  - **Custom Assets:** "Custom assets created by yourself or your team can also be imported into Highrise Studio, including unique character models, custom textures, and scripted objects" — export in a compatible format → import into Unity → set up materials → script interactions → test and refine.
- Highrise Create, Lecture 5 "Importing Assets" (create.highrise.game): external files enter via drag-and-drop into Unity (.zip files auto-extract/import; .unitypackage via Assets > Import Package > Custom Package); the same lecture warns some Highrise Asset Catalog assets cost Gold — a Sketchfab CC0/CC BY model avoids that entirely.
- Highrise's 2026 Studio guide (highrise.game/blog): "Importing an Asset: … you'll import external files (like FBX or OBJ models) into your Project Panel… Once an asset is in your Project Panel, you can drag it into the Scene View."
- Highrise Studio itself has FBX-specific handling (Studio 0.1.5 notes: importing FBX meshes auto-attaches the default material texture when the texture/material is in the same folder as the FBX or a same-named parent folder) — keep FBX textures beside the FBX file.

### Format preference for Unity

1. **FBX — prefer this.** Unity's model importer reads .FBX natively (also .OBJ, .DAE/Collada, .3DS, .DXF, and via conversion .BLEND etc. — Unity Manual, "How do I import Models from my 3D app?"). Drag the file into the project's Assets/Project window and Unity imports it as a model asset with Model/Materials import settings in the Inspector. Best choice when the Sketchfab "original format" is FBX, and the safest choice for anything animated/rigged.
2. **OBJ — acceptable fallback for static props.** Native Unity support, but no animation, and materials ride in a separate .MTL file plus loose textures — keep OBJ + MTL + textures together in the same folder or the model arrives grey.
3. **GLB / glTF — works, but NOT natively.** Unity has no built-in glTF importer. Two routes:
   - **Importer package:** install Unity's glTFast via Package Manager → + → "Add package by name" → `com.unity.cloud.gltfast` (older name `com.atteneder.gltfast`). After that, .glb/.gltf import like other models, as prefabs with meshes/materials/textures. glTFast supports Built-in/URP/HDRP pipelines; a shader/pipeline mismatch shows up as a magenta model — set the render pipeline up first / reimport if that happens.
   - **Convert instead (no project package change):** open the GLB in Blender (free) and export FBX, then import the FBX natively. This is the lower-risk route for a Highrise project because it adds no new package to a project whose Unity version is pinned by Studio Hub.
4. **USDZ — do not use.** Apple AR format; Unity/Highrise path does not consume it.

### Steps in order (once downloads are authorised)

1. On Sketchfab (signed in with a free account): turn on the **Downloadable** filter, and filter/choose **CC0 or CC BY** models only.
2. On each model page, click **Download**, read the license in the window, and **copy the attribution line** into a credits file for the project.
3. Download the **original format if it is FBX**; otherwise download **GLB** (choose a modest texture resolution) and plan a Blender → FBX conversion, or OBJ+MTL for a simple static prop. Avoid USDZ/STL.
4. Unzip keeping the model's files together (FBX + its textures in the same folder; glTF ZIP's .gltf/.bin/textures paths untouched).
5. If GLB route without conversion: add `com.unity.cloud.gltfast` in Package Manager first, then import.
6. In the Highrise Studio Unity project: drag the model (and textures) into the Project/Assets panel; check the Inspector's Model tab (scale — 1 Unity unit = 1 metre; fix centimetre-scale FBX with Convert Units / Scale Factor) and Materials tab (extract/remap materials if they arrive pink or grey).
7. Drag the imported prefab into the scene, add colliders deliberately (don't rely on auto-generated ones), and check poly count / texture size — Highrise worlds run on phones, so favour low-poly models and the lower-texture GLB variants; replace or decimate anything heavy.
8. Test in Play, view it in-world, and only then treat it as placed. Keep the license/attribution record with the asset.

## 4. Blockers and cautions

- **No hard platform blocker:** Highrise's own docs support external/custom model imports into a world build.
- **Download gate (human step):** downloads need a signed-in Sketchfab account, and only creator-enabled downloadable models can be taken. Models without a Download button are off-limits.
- **Format friction (the one real technical blocker):** Sketchfab's headline auto-formats are glTF/GLB and USDZ — neither imports into Unity out of the box (USDZ not at all). Solved by preferring FBX originals or converting GLB → FBX in Blender; only install glTFast if the project owner accepts adding a package to the pinned Studio Unity project.
- **License traps:** NC (non-commercial) and ND (no-derivatives) models must be excluded up front — they are common enough in free search results that the filter has to be checked per model, at download time.
- **Performance:** Sketchfab models are made for viewing, not for a phone-run world — high poly counts and 4K/8K textures are common. Budget a scale/material/optimisation pass per model (Highrise's own importing guide lists "Optimize" as a step).
- **Materials can break in transit:** glTF-only shaders/features don't export, FBX textures must sit beside the FBX, OBJ needs its MTL — expect a materials fix-up pass in the Inspector for most models.

## Sources (public pages only)

- Sketchfab Help — glTF, GLB, and USDZ: https://help.sketchfab.com/en/articles/16152669-gltf-glb-and-usdz
- Sketchfab Help — Downloading your own 3D models (formats: original, glTF, USDZ): https://help.sketchfab.com/en/articles/16152219-downloading-your-own-3d-models
- Sketchfab Help — Crediting users for 3D model downloads (CC licenses, attribution, Standard license): https://help.sketchfab.com/en/articles/16152215-crediting-users-for-3d-model-downloads
- Sketchfab Help — Sketchfab Store licenses (Store closed; free models via the Downloadable filter): https://help.sketchfab.com/en/articles/16152225-sketchfab-store-licenses-store-closed
- Sketchfab Developers — Download API Guidelines ("Downloading models requires users to be authenticated with a Sketchfab account"; 700,000+ CC models): https://sketchfab.com/developers/download-api/guidelines
- Sketchfab Community Blog — An Introduction to Creative Commons Licenses (CC BY default; NC / ND / SA meanings): https://sketchfab.com/blogs/community/an-introduction-to-creative-commons-licenses/
- Highrise Create — Importing Assets (external sources + custom assets into Highrise Studio): https://dev-create.highrise.game/learn/studio/create/assets/overview
- Highrise Create — Lecture 5: Importing Assets (.zip drag-and-drop, .unitypackage import, Gold warning): https://create.highrise.game/learn/studio/create/beginner-guide/lecture-five
- Highrise — How to Build a 3D World with Highrise Studio (import FBX/OBJ into the Project Panel, drag into Scene): https://highrise.game/blog/how-to-build-a-3d-world-with-highrise-studio
- Unity Manual — How do I import Models from my 3D app? (native formats: FBX, DAE, 3DS, DXF, OBJ): https://docs.unity3d.com/450/Documentation/Manual/HOWTO-importObject.html
- Unity glTFast usage (Package Manager name `com.unity.cloud.gltfast`; GLB/glTF need an importer, Unity does not read them natively): https://3dassets.dev/blog/import-glb-models-unity and https://www.cuberta.com/blog/ai-generated-environments-in-unity/
