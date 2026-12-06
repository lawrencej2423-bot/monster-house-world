#!/usr/bin/env python3
"""merge_shell_extension.py -- merge shell_extension_placements.json into
editor-build/placements.json for the editor-side static build
(WorldBuilderEditor.cs), WITHOUT touching the 203 base entries' data.

What it does:
  1. Loads the base placements.json (203 entries) and the shell-extension
     file (same flat schema: name, asset, x, y, z, ry, hasScale, sx, sy,
     sz, active).
  2. Validates the extension entries:
       - every field present, correct type;
       - no duplicate names (inside the extension file or vs the base),
         EXCEPT the names in REPLACE_OVERRIDES (currently just
         "SmokeWisp"): those are deliberate REPLACE-in-place overrides
         of the base entry of the same name (see point 3a). Any other
         duplicate vs the base still fails validation;
       - no entry named "SpawnPoint" (the builder skips it by design);
       - every `asset` key is one of the 132 template keys already used
         by the base file (i.e. already stocked under BuilderTemplates);
         a new key would come back as missing>0 on the build -- restock
         the template in the editor first, then re-run this merge.
  3. Sets active=false on the 7 legacy entries in the merged copy
     (the 6 legacy Zone-H entries MonsterHouse_Facade, MonsterHouse_Roof,
     HousePorch, EyeWindow_L, EyeWindow_R, DoorMouth, plus Chimney_Small
     -- the old straight chimney, hidden so it does not overlap
     ChimneyCrook_Base) so the rebuild clones them INACTIVE instead
     of deleting their data. Reversible: flip active back to true.
     Pass --keep-legacy-active to skip this.
  3a. REPLACE-in-place overrides: an extension entry whose name is in
     REPLACE_OVERRIDES replaces the base entry of the same name AT ITS
     ORIGINAL POSITION in the merged list (it is not appended, and no
     duplicate is created). Currently: "SmokeWisp" -- the base wisp at
     (18.6, 22.3, 28.7) is replaced by the extension wisp at
     (17.9, 25.6, 28.7), above the crooked chimney.
  4. Writes the merged file to placements_merged.json next to this
     script (override with OUT). The base placements.json is NEVER
     modified by this script.

Usage:
    python3 merge_shell_extension.py [EXT.json] [OUT.json]

Defaults: EXT = ./shell_extension_placements.json,
          OUT = ./placements_merged.json

Stdlib only. Python 3.8+.
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "editor-build" / "placements.json"
DEFAULT_EXT = HERE / "shell_extension_placements.json"
DEFAULT_OUT = HERE / "placements_merged.json"

LEGACY_HIDE = [
    "MonsterHouse_Facade",
    "MonsterHouse_Roof",
    "HousePorch",
    "EyeWindow_L",
    "EyeWindow_R",
    "DoorMouth",
    # Old straight chimney -- hidden so it does not overlap
    # ChimneyCrook_Base, which sits at the same spot.
    "Chimney_Small",
]

# Extension entries with these names REPLACE the base entry of the same
# name in place (at the base entry's original position) instead of being
# appended -- and instead of failing the duplicate-name validation that
# still applies to every other name.
REPLACE_OVERRIDES = {
    "SmokeWisp",
}

REQUIRED = {
    "name": str, "asset": str,
    "x": (int, float), "y": (int, float), "z": (int, float),
    "ry": (int, float),
    "hasScale": bool,
    "sx": (int, float), "sy": (int, float), "sz": (int, float),
    "active": bool,
}


def load_entries(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    entries = data.get("entries")
    if not isinstance(entries, list):
        raise SystemExit("FAIL: %s has no top-level 'entries' list" % path)
    return entries


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate_extension(ext_entries, base_names, base_assets):
    problems = []
    seen = set()
    for i, e in enumerate(ext_entries):
        tag = "extension entry #%d (%s)" % (i, e.get("name", "?"))
        field_problems = 0
        for field, types in REQUIRED.items():
            if field not in e:
                problems.append("%s: missing field '%s'" % (tag, field))
                field_problems += 1
            elif field in ("x", "y", "z", "ry", "sx", "sy", "sz"):
                if not is_num(e[field]):
                    problems.append("%s: '%s' is not a number" % (tag, field))
                    field_problems += 1
            elif not isinstance(e[field], types):
                problems.append("%s: '%s' has the wrong type" % (tag, field))
                field_problems += 1
        if field_problems:
            continue
        name = e["name"]
        if name == "SpawnPoint":
            problems.append("%s: 'SpawnPoint' is skipped by the builder "
                            "by design -- name the piece something else" % tag)
        if name in seen:
            problems.append("%s: duplicate name inside the extension file"
                            % tag)
        if name in base_names and name not in REPLACE_OVERRIDES:
            problems.append("%s: name already exists in base placements "
                            "-- the builder would clone two objects with "
                            "the same name" % tag)
        seen.add(name)
        if e["asset"] not in base_assets:
            problems.append("%s: asset key '%s' is not one of the 132 "
                            "stocked template keys -- restock it under "
                            "BuilderTemplates first" % (tag, e["asset"]))
    return problems


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    keep_legacy = "--keep-legacy-active" in argv
    argv = [a for a in argv if not a.startswith("--")]
    ext_path = Path(argv[0]) if len(argv) > 0 else DEFAULT_EXT
    out_path = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUT

    base_entries = load_entries(BASE)
    if len(base_entries) != 203:
        raise SystemExit("FAIL: base placements.json has %d entries, "
                         "expected 203 -- aborting" % len(base_entries))
    base_names = {e["name"] for e in base_entries}
    base_assets = {e["asset"] for e in base_entries}

    ext_entries = load_entries(ext_path)
    problems = validate_extension(ext_entries, base_names, base_assets)
    if problems:
        for p in problems:
            print("  " + p)
        raise SystemExit("FAIL: %d problem(s) -- nothing written"
                         % len(problems))

    merged = [dict(e) for e in base_entries]
    hidden = 0
    if not keep_legacy:
        for e in merged:
            if e["name"] in LEGACY_HIDE and e["active"]:
                e["active"] = False
                hidden += 1
    # REPLACE-in-place overrides (e.g. SmokeWisp) take the base entry's
    # slot; every other extension entry is appended.
    base_index = {e["name"]: i for i, e in enumerate(merged)}
    replaced = 0
    appended = 0
    for e in ext_entries:
        if e["name"] in REPLACE_OVERRIDES and e["name"] in base_index:
            merged[base_index[e["name"]]] = dict(e)
            replaced += 1
        else:
            merged.append(dict(e))
            appended += 1

    out_path.write_text(json.dumps({"entries": merged}, indent=2) + "\n",
                        encoding="utf-8", newline="\n")

    n = len(ext_entries)
    print("merge_shell_extension: wrote %s" % out_path)
    print("  base entries:        %d (data untouched)" % len(base_entries))
    print("  extension entries:   %d" % n)
    print("  replaced in place:   %d (REPLACE_OVERRIDES: %s)"
          % (replaced, ", ".join(sorted(REPLACE_OVERRIDES))))
    print("  appended entries:    %d" % appended)
    print("  merged entries:      %d" % len(merged))
    print("  legacy hidden:       %d of %d%s"
          % (hidden, len(LEGACY_HIDE),
             " (skipped by --keep-legacy-active)" if keep_legacy else ""))
    print("  expected build log:  [WorldBuilderEditor] placed=%d "
          "skipped=1 missing=0" % (len(merged) - 1))
    print("  (the %d hidden legacy pieces are inside that placed count -- "
          "they clone inactive)" % (0 if keep_legacy else hidden))
    return 0


if __name__ == "__main__":
    sys.exit(main())
