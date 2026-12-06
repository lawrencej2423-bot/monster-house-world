#!/usr/bin/env python3
"""make_placements_json.py -- repo manifests -> placements.json for the
editor-side static build (WorldBuilderEditor.cs).

This is the JSON twin of repo/12-finisher/convert_placements.py's Lua
module: it imports that converter's load_placements() so the entry list
(names, coordinates, duplicate resolution) is byte-for-byte the same data
the runtime builder consumes -- only the envelope differs. Duplicates are
resolved interior-wins, matching the deployed Placements.lua.

Per-entry output schema (flat, JsonUtility-friendly):

    name     string  placement name (clone takes this name)
    asset    string  template key: entry's `asset` if present, else `name`
                     (the runtime builder's own defaulting rule)
    x, y, z  numbers world position
    ry       number  yaw degrees: `rotation` when numeric, the y of a
                     rotation {x,y,z} table, else 0
    hasScale bool    whether `scale` was present
    sx..sz   numbers scale components (1 when no scale; a numeric scale
                     is uniform and fills all three)
    active   bool    entry's `active` if present, else true

Output: {"entries": [ ... ]} written next to this script by default.

Usage:
    python3 make_placements_json.py [OUT.json]

Stdlib only. Python 3.8+.
"""

import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORLD_BUILDING = HERE.parents[1]  # editor-build -> ec2-setup -> world-building
REPO_ROOT = WORLD_BUILDING / "repo"
CONVERTER = REPO_ROOT / "12-finisher" / "convert_placements.py"
DEFAULT_OUT = HERE / "placements.json"


def load_converter():
    spec = importlib.util.spec_from_file_location("convert_placements",
                                                  CONVERTER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def is_num(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def yaw_of(entry):
    rot = entry.get("rotation")
    if is_num(rot):
        return float(rot)
    if isinstance(rot, dict):
        y = rot.get("y", 0)
        return float(y) if is_num(y) else 0.0
    return 0.0


def scale_of(entry):
    """Return (hasScale, sx, sy, sz)."""
    scale = entry.get("scale")
    if is_num(scale):
        s = float(scale)
        return True, s, s, s
    if isinstance(scale, dict):
        def comp(axis):
            v = scale.get(axis, 1)
            return float(v) if is_num(v) else 1.0
        return True, comp("x"), comp("y"), comp("z")
    return False, 1.0, 1.0, 1.0


def to_json_entry(entry):
    has_scale, sx, sy, sz = scale_of(entry)
    active = entry.get("active")
    return {
        "name": entry["name"],
        "asset": entry.get("asset") or entry["name"],
        "x": float(entry["x"]),
        "y": float(entry["y"]),
        "z": float(entry["z"]),
        "ry": yaw_of(entry),
        "hasScale": has_scale,
        "sx": sx,
        "sy": sy,
        "sz": sz,
        "active": True if active is None else bool(active),
    }


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = Path(argv[0]) if argv else DEFAULT_OUT

    converter = load_converter()
    entries, stats = converter.load_placements(REPO_ROOT, interior_wins=True)
    json_entries = [to_json_entry(e) for e in entries]

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps({"entries": json_entries}, indent=2) + "\n",
        encoding="utf-8", newline="\n")

    # ---- verification summary -------------------------------------------
    by_name = {e["name"]: e for e in json_entries}
    asset_counts = Counter(e["asset"] for e in json_entries)
    poker = by_name.get("PokerTable_Main")
    checks = [
        ("203 entries", len(json_entries) == 203),
        ("PokerTable_Main present", poker is not None),
        ("PokerTable_Main x == 207.5",
         poker is not None and poker["x"] == 207.5),
        ("SpawnPoint present", "SpawnPoint" in by_name),
    ]
    print("make_placements_json: wrote %s" % out_path)
    print("  entries: %d (per part: %s)"
          % (len(json_entries),
             ", ".join("%s=%d" % kv for kv in stats["per_part"].items())))
    print("  duplicates resolved (interior-wins): %d" % len(stats["duplicates"]))
    print("  UnityBox-keyed entries: %d" % asset_counts.get("UnityBox", 0))
    print("  asset histogram: %s"
          % ", ".join("%s=%d" % kv for kv in sorted(asset_counts.items())
                      if kv[1] > 1 or kv[0].startswith("Unity")))
    ok = True
    for label, passed in checks:
        print("  check %-28s %s" % (label, "OK" if passed else "FAIL"))
        ok = ok and passed
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
