#!/usr/bin/env python3
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "scanner"))
from detect import detect_target

def main():
    if len(sys.argv) < 3:
        print("Usage: scaffold_profile.py <name> <game_folder_or_apk> [app_id]")
        sys.exit(1)

    name = sys.argv[1]
    target = sys.argv[2]
    app_id = sys.argv[3] if len(sys.argv) > 3 else ""

    info = detect_target(target)
    if "error" in info:
        print(info["error"])
        sys.exit(1)

    slug = "".join(c.lower() if c.isalnum() else "_" for c in name).strip("_")
    out_path = os.path.join(BASE, "profiles", f"{slug}.json")
    profile = {
        "app_id": app_id,
        "name": name,
        "engine": info.get("engine", info.get("format", "Unknown")),
        "backend": info["backend"],
        "output": info["output"],
        "known_issues": [],
        "target_path": target,
    }
    with open(out_path, "w") as f:
        json.dump(profile, f, indent=2)
        f.write("\n")
    print(f"Created: {out_path}")

if __name__ == "__main__":
    main()
