# Texture Research — Monster House Texture Phase

Researched 2026-12-08 from Highrise Studio docs (create.highrise.game / dev-create.highrise.game),
Unity URP docs, and this project's own verified scene work.
Project context: Unity 6000.0.67f1, Highrise Studio package com.pz.studio 0.29.15,
230 primitive pieces (boxes/cylinders) with flat-color materials.

Confidence labels: **[DOC]** = stated in Highrise/Unity docs · **[PROJECT]** = verified in our own scene ·
**[UNVERIFIED]** = could not be confirmed from docs.

---

## 1. Can custom texture images be imported and applied to primitives?

**YES. [DOC]**

- Highrise's official "Importing Assets" guide lists three routes, and **Custom Assets** explicitly
  includes "custom textures": export/create the asset, import into Unity, "Set Up Materials:
  Configure materials and textures for custom models."
  (https://dev-create.highrise.game/learn/studio/create/assets/overview)
- The same guide documents the **Unity Asset Store** route for "models, textures, and animations":
  download → import into Unity → organize → "Apply Materials: Assign textures and materials to models."
- Highrise's 2026 Studio guide confirms the Project Panel holds "3D models, textures, sound files,
  and scripts" and that material properties include "color, texture, and shininess" — a plain gray
  wall can become a brick wall by editing the material in the Inspector.
  (https://highrise.game/blog/how-to-build-a-3d-world-with-highrise-studio)
- Practically this is stock Unity: drag image files (PNG/JPG/TGA/PSD etc.) into the Project panel
  (or copy into the project's Assets folder), they become Texture2D assets, then drop them into a
  material's Base Map slot and assign that material to any object — primitives included.
  Nothing in Highrise Studio blocks this; Studio worlds are ordinary Unity projects plus the
  Highrise package.

**Answer for us:** we can generate/find siding, shingle, and weathered-wood images, import them
into the MonsterHouse project, and apply them to the existing 230 pieces via materials.
No rebuild of geometry is required.

## 2. How are materials created/edited? What properties?

**Standard Unity material workflow. [DOC] + [PROJECT]**

- Create: Project panel → right-click → Create → Material. Select it, pick the shader in the
  Inspector, set its maps/values, then drag the material onto objects (or assign it in each
  object's MeshRenderer).
- **[PROJECT]** Our scene already proves the pipeline: `eyeorange` (#FFA63D base + emission) and
  `toothgrey` (#54646E) were created in this project as **URP Lit** materials and are assigned and
  saved in Room.unity. Any new texture material should use the same shader family: the built-in
  "Lit" material the existing pieces already use.
- URP **Lit** shader properties (Unity docs,
  https://docs.unity.com/en-us/engine/6000.7/manual/materials-and-shaders/built-in/shaders-in-universalrp/reference/lit-shader):
  - **Surface Options:** Workflow Mode (Metallic or Specular), Surface Type (Opaque/Transparent),
    Blending, alpha clipping, specular highlights / environment reflections toggles, Receive Shadows.
  - **Surface Inputs (the maps):**
    - **Base Map** — the diffuse/albedo texture, plus a tint **Color**. This is the slot for
      siding/shingle/wood images.
    - **Metallic Map** (or Specular Map in specular workflow) + slider.
    - **Normal Map** — bump/relief texture + Normal Scale slider. Usable for shingle/siding relief.
    - **Height Map**, **Occlusion Map**, **Detail Map** (with its own detail tiling/mask),
      **Emission** map + emission color (how the eye windows glow).
  - **Tiling and Offset:** every map slot exposes **Tiling (X, Y)** and **Offset (X, Y)** — the
    Base Map's tiling/offset is the main one and drives repeat count across the surface.
    For tiling to actually repeat, the texture's import **Wrap Mode must be set to Repeat**.
  - **Advanced:** render queue, GPU instancing, etc.
- Highrise also exposes Unity's Material class to Lua (color, renderQueue, Get/SetColor/Float…)
  (https://create.highrise.game/learn/studio-api/classes/Material), but for static house surfaces
  the editor route above is the right one — no scripting needed.

## 3. Do Box/Cylinder primitives have usable UVs for tiling?

**YES — with one big caveat. [DOC — standard Unity behavior]**

- Unity's built-in **Cube** maps UV 0–1 across **each face**. A texture set to Repeat with material
  Tiling (e.g. 3×2) repeats that many times per face. Fully usable for siding/shingles.
- Unity's built-in **Cylinder**: the side wraps U 0–1 around the circumference and V 0–1 along the
  height; the caps are planar-mapped circles. Usable — a wood texture on our porch columns / tree
  trunks will wrap around the side sensibly.
- **THE CAVEAT — texel density is not world-scaled.** Primitive UVs are normalized per face,
  regardless of the object's real size or scale. Our pieces are *scaled* primitives of wildly
  different sizes (long siding boards, thin wrinkle strips, big roof planes, small teeth).
  One shared "siding" material with Tiling 1×1 would stretch the same image across a 20-unit
  wall AND across a 0.3-unit trim strip — shingles would be huge on one piece and tiny on another.
  Mitigations, in order of effort:
  1. **Per-size material variants:** clone the material and adjust Tiling per size class
     (walls / roof / trim / teeth). Cheap, no geometry change. Probably the right first pass.
  2. **Accept stylization:** Highrise's own art guide favors flat blocks of tone over realistic
     rendering (see §6) — a subtle, low-contrast texture hides density differences well.
  3. **Replace hero surfaces with custom meshes** with world-scale UVs (Blender) — most work,
     only worth it if variants look bad in the photo gate.
- Teeth note: the 16 teeth are thin boxes; a wood texture at per-face 0–1 will read as one plank
  per tooth, which actually suits splintered boards — but tiling must be ~1×1 there, not the
  wall tiling. Teeth need their own material variant.

## 4. Built-in materials/textures in the Highrise Asset Catalog?

**No documented tiling-texture library. [DOC] with an [UNVERIFIED] edge.**

- The official Asset Catalog guide describes the catalog as "premade assets, including **models,
  decals, audio files, and plugins**" — searchable by keyword, filterable by category
  (Furniture, Landscapes, Vehicles…). It does **not** document a library of surface
  materials/tiling textures (no "wood siding texture" or "roof shingles texture" entries in the
  docs). (https://create.highrise.game/learn/studio/create/assets/highrise-catalog)
- What the catalog *does* offer that helps: **pre-textured models** (houses, trees, fences, props).
  A downloaded model's materials live in the project after import and can be re-assigned to other
  objects — a possible source of a wood look, subject to that asset's license/terms.
- The documented route for actual surface textures is the **Unity Asset Store** (categories
  include Textures) or **custom import** (§1) — e.g. free CC0 seamless wood/shingle textures
  brought in as custom assets. That is the realistic path for siding + shingles.
- **[UNVERIFIED]:** I could not browse the live in-editor catalog item-by-item from web docs, so
  I cannot swear no texture packs exist in it today. Worth a 5-minute search inside the catalog
  window on the box ("wood", "roof", "texture") before sourcing externally.

## 5. Texture size/format limits for uploaded worlds

**No official hard limit published. [UNVERIFIED as a hard cap] — but clear guidance exists.**

- Highrise's publishing docs describe an Upload flow with a **Project Validator** window that
  "may pop up to highlight any issues that need fixing before your world can be uploaded" —
  i.e. problems are caught at upload, but the docs publish **no numeric texture cap or world-size
  cap**. (https://create.highrise.game/learn/studio/distribute/publishing-world)
- Highrise's own community optimization guidance (posted on create.highrise.game/news, from the
  Flutter Park perf pass):
  - Shrink large **sprite textures to 256×256 or 512×512**.
  - Keep image sizes in **powers of two** or divisible by four.
  - Reduce download size overall — Highrise is mobile-first; heavy worlds load slowly and heat
    phones.
- Practical rules for this phase (consistent with the above + standard Unity mobile practice):
  - Textures **512×512** default, **1024×1024 max** for the biggest hero surfaces (roof, siding).
  - **Power-of-two** dimensions, Wrap Mode = Repeat, seamless/tileable images only.
  - **Few textures, reused everywhere:** one siding, one shingle, one weathered wood, one dark
    wood = 4 textures for the whole house. Reuse keeps download size and memory tiny.
  - JPG for opaque textures (smaller); PNG only where alpha is needed.
  - If the Project Validator complains at upload, it will name the issue then — nothing found in
    docs suggests our 4-texture plan comes anywhere near a limit.

## 6. Style warning from Highrise's own art guide

Highrise's "Drawing & Designing" guide: the house style is **flat blocks of light/dark tone,
cel-shaded, not photorealistic** — "we don't use gradients," avoid over-rendering and painterly
realism. (https://create.highrise.game/learn/designer-resources/artguides/drawing)
Photo-real wood textures may look *wrong* in-world even if they import fine. Best fit:
**simple, low-contrast, slightly hand-painted seamless textures** (or photo textures toned down),
so the house reads as textured without fighting the game's look.

---

## Bottom line for the texture phase

1. Import 3–4 seamless textures (siding, shingles, weathered wood, dark wood) as custom assets. ✔ documented
2. Make one URP Lit material per texture; per-size **tiling variants** for walls / roof / trim / teeth. ✔ proven pattern in our scene
3. Assign to the existing 230 pieces — no geometry rebuild. ✔
4. Keep textures ≤1024, power-of-two, JPG, reused. ✔ per Highrise optimization guidance
5. Quick in-catalog search first ("wood"/"roof"/"texture") in case a ready pack exists. [UNVERIFIED whether any does]
6. Verify with the yard-level photo gate after texturing — texture density problems (§3 caveat)
   will show there first.

## Sources

- Importing Assets — https://dev-create.highrise.game/learn/studio/create/assets/overview
- Highrise Asset Catalog guide — https://create.highrise.game/learn/studio/create/assets/highrise-catalog
- Unity Asset Store guide — https://production-create.highrise.game/learn/studio/create/assets/unity-store
- How to Build a 3D World with Highrise Studio (2026) — https://highrise.game/blog/how-to-build-a-3d-world-with-highrise-studio
- Publish Your World (Project Validator) — https://create.highrise.game/learn/studio/distribute/publishing-world
- Material class (Lua API) — https://create.highrise.game/learn/studio-api/classes/Material
- URP Lit shader reference — https://docs.unity.com/en-us/engine/6000.7/manual/materials-and-shaders/built-in/shaders-in-universalrp/reference/lit-shader
- Drawing & Designing (house style) — https://create.highrise.game/learn/designer-resources/artguides/drawing
- Community optimization notes — https://create.highrise.game/news
