#!/usr/bin/env python3
"""Build Department readiness check.

Mechanical only: verifies the build packet on disk is complete and
consistent. It fixes nothing, downloads nothing, and never claims
the world LOOKS right — visual verdicts need a viewed screenshot
(Screenshot Checker rule).

Usage: python3 build_check.py [--root <repo-root>]
Exit code 0 = ready, 1 = not ready.
"""
import argparse, json, pathlib, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    args = ap.parse_args()
    root = pathlib.Path(args.root)
    fails, oks = [], []

    # 1. All JSON manifests parse
    manifests = sorted(p for p in root.rglob("*.json")
                       if ".git" not in p.parts and "__pycache__" not in p.parts)
    for m in manifests:
        try:
            json.loads(m.read_text(encoding="utf-8")); oks.append(f"JSON ok: {m.relative_to(root)}")
        except Exception as e:
            fails.append(f"JSON BAD: {m.relative_to(root)}: {e}")

    # 2. Facade manifest present
    facade = root / "02-house-facade" / "facade_manifest.json"
    if facade.exists():
        oks.append("facade manifest present")
    else:
        fails.append("facade manifest MISSING")

    # 3. Door-revert script: reverted naming, no leftover ExitDoor_Trigger
    door = root / "10-interior" / "TeleportDoor.lua"
    if door.exists():
        text = door.read_text(encoding="utf-8", errors="replace")
        if "TeleportDoor_InteriorExit = {" in text:
            oks.append("TeleportDoor.lua has reverted InteriorExit key")
        else:
            fails.append("TeleportDoor.lua missing reverted InteriorExit key")
        if "ExitDoor_Trigger" in text:
            fails.append("TeleportDoor.lua still contains ExitDoor_Trigger")
        else:
            oks.append("TeleportDoor.lua clean of ExitDoor_Trigger")
    else:
        fails.append("TeleportDoor.lua MISSING")

    # 4. Build department files present
    for name in ("DEPARTMENT.md", "BUILD_ORDER.md"):
        if (root / "13-build-department" / name).exists():
            oks.append(f"build department file present: {name}")
        else:
            fails.append(f"build department file MISSING: {name}")

    for line in oks:
        print(f"PASS  {line}")
    for line in fails:
        print(f"FAIL  {line}")
    print(f"\n{len(oks)} pass, {len(fails)} fail")
    print("NOTE: this check says nothing about how the house LOOKS. "
          "The facade photo gate in BUILD_ORDER.md Step 4 decides that.")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
