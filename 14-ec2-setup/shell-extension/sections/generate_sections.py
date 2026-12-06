#!/usr/bin/env python3
"""
Sectional shell build generator (LJ rule, 2026-12-06: build in SECTIONS,
verify each before the next -- NOT all at once).

Reads ../placements_merged.json (231 entries, verified) and writes, in this
folder:
  section_1..6_<slug>.json   ONLY that section's entries
  cum0_context.json          all non-shell entries (already-built world)
  cum1..cum6.json            context + sections 1..N (the files actually
                             loaded into Assets/Scripts/placements.json,
                             one step at a time, in order)

WorldBuilderEditor does a CLEAN REBUILD from ONE placements.json, so a
section-only file must NEVER be loaded alone (it would delete everything
else). Sectional building = cumulative files, one step at a time.

SpawnPoint: its entry lives in the context set and is present in EVERY
cumulative file. The builder always skips it (skipped=1); the scene's own
SpawnPoint at (20, 0, 3) is used and is never touched by a rebuild.
Expected build line for any cumulative file:
  [WorldBuilderEditor] placed = (entries - 1)  skipped=1  missing=0
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
MERGED = HERE.parent / "placements_merged.json"

SECTIONS = [
    ("1_shell_depth", "Foundation + floor + side/back walls (the new shell depth)", [
        # legacy whole-object facade (inactive in merged file) -- belongs to this section's check
        "MonsterHouse_Facade",
        # base structure
        "HouseFoundation", "LowerWall", "UpperWall",
        # shell extension: side walls, foundation returns, corner boards
        "SideWall_West_Lower", "SideWall_West_Upper", "SideWall_East_Lower", "SideWall_East_Upper",
        "FoundationReturn_West", "FoundationReturn_East",
        "CornerBoard_West", "CornerBoard_East",
        # shell extension: back wall
        "BackWall_Lower", "BackWall_Upper",
        # shell extension: floor + second-storey slab + ceiling beams
        "HouseFloor_Main", "SecondStoreySlab",
        "CeilingBeam_1", "CeilingBeam_2", "CeilingBeam_3",
    ]),
    ("2_siding", "Siding + wrinkles / nose point", [
        "SidingWrinkle_L1", "SidingWrinkle_L2", "SidingWrinkle_R1", "SidingWrinkle_R2",
        "SidingWrinkle_Centre", "NosePoint_Hub",
        "SideSidingWrinkle_W1", "SideSidingWrinkle_W2", "SideSidingWrinkle_E1", "SideSidingWrinkle_E2",
        "BackSidingWrinkle_L", "BackSidingWrinkle_R",
    ]),
    ("3_porch_mouth", "Porch / mouth (lips, jaw, teeth, door rest layer)", [
        "HousePorch", "DoorMouth",  # legacy, inactive
        "PorchFloor", "PorchSteps", "PorchPostSet", "PorchRail_Low", "PorchInteriorShadow",
        "PorchRoof_WestHalf", "PorchRoof_EastHalf", "PorchRoofPeak",
        "PorchLantern_L", "PorchLantern_R",
        "FrontDoor_Open", "DoorGlow_Plane", "DoorLightSpill", "DoorLight_Pool",
        "MouthInterior_Black",
        *[f"UpperTooth_{i}" for i in range(1, 10)],
        *[f"LowerTooth_{i}" for i in range(1, 8)],
        "PorchFloor_LowerJaw",
    ]),
    ("4_eyes_brow", "Eyes + dormer + brow", [
        "EyeWindow_L", "EyeWindow_R",  # legacy, inactive
        "EyeWindow_Left_Flat", "EyeDormerBox_Right", "EyeWindow_Right_4Pane", "DormerRoof_Right",
        "EyeHalo_Left", "EyeHalo_Right",
        "EaveBeam_West", "EaveBeam_CentreDip", "EaveBeam_East",
        "ShingleSkirtBand",
        *[f"SkirtShard_{i}" for i in range(1, 7)],
    ]),
    ("5_roof_chimney", "Roof (front + rear) + crooked chimney + smoke", [
        "MonsterHouse_Roof", "Chimney_Small",  # legacy, inactive
        "RoofFrontSlab", "GableEnd_West", "GableEnd_East", "RidgeCap",
        *[f"ShingleScatter_{i}" for i in range(1, 5)],
        "RoofHole_1", "RoofHole_2",
        "RoofRearSlab", "RearEaveBeam",
        "ChimneyCrook_Base", "ChimneyCrook_Band", "ChimneyCrook_Elbow", "ChimneyCrook_Top", "ChimneyCrook_Cap",
        "SmokeWisp",
    ]),
    ("6_yard_framing", "Yard framing (trees, signs, mist, moon rim)", [
        "GnarledTree_Left_Trunk", "GnarledBranch_L1", "GnarledBranch_L2",
        "GnarledTree_Right_Trunk", "GnarledBranch_R1", "GnarledBranch_R2",
        "GroveSilhouette_West", "GroveSilhouette_East",
        "TwistedTree", "GnarledTree_West", "GnarledTree_East",
        "LawnSign_KeepAway", "LawnSign_Beware",
        "Fence_South_W", "Fence_South_E", "Fence_West", "Fence_East", "Fence_North_W", "Fence_North_E",
        "MistBand_Base", "MoonRimLight",
    ]),
]

def main():
    data = json.loads(MERGED.read_text())
    entries = data["entries"]
    by_name = {e["name"]: e for e in entries}
    if len(by_name) != len(entries):
        sys.exit("FAIL: duplicate names in merged file")
    claimed = {}
    for slug, _title, names in SECTIONS:
        for n in names:
            if n not in by_name:
                sys.exit(f"FAIL: section {slug} names missing entry {n}")
            if n in claimed:
                sys.exit(f"FAIL: {n} claimed by both {claimed[n]} and {slug}")
            claimed[n] = slug
    section_entries = {
        slug: [by_name[n] for n in names] for slug, _t, names in SECTIONS
    }
    context = [e for e in entries if e["name"] not in claimed]
    if "SpawnPoint" not in {e["name"] for e in context}:
        sys.exit("FAIL: SpawnPoint must be in the context set")

    def write(fname, ents):
        out = {"entries": ents}
        (HERE / fname).write_text(json.dumps(out, indent=2) + "\n")
        return len(ents)

    print(f"merged entries: {len(entries)}")
    ctx_n = write("cum0_context.json", context)
    print(f"cum0_context.json: {ctx_n} entries -> placed={ctx_n-1} skipped=1 missing=0")
    cumulative = list(context)
    for i, (slug, _t, _names) in enumerate(SECTIONS, start=1):
        n = write(f"section_{slug}.json", section_entries[slug])
        cumulative = cumulative + section_entries[slug]
        cn = write(f"cum{i}_after_section_{i}.json", cumulative)
        print(f"section_{slug}.json: {n} entries | cum{i}: {cn} entries -> placed={cn-1} skipped=1 missing=0")
    if len(cumulative) != len(entries) or {e['name'] for e in cumulative} != set(by_name):
        sys.exit("FAIL: final cumulative file does not equal the merged file set")
    print(f"FINAL cum6 == merged set: {len(cumulative)} entries -> placed={len(cumulative)-1} skipped=1 missing=0")

if __name__ == "__main__":
    main()
