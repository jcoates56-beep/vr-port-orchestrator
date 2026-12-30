#!/usr/bin/env python3
import json
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ORCH = os.path.join(BASE, "orchestrate.py")
sys.path.insert(0, os.path.join(BASE, "scanner"))
from detect import detect_target

SKIP_PREFIXES = (
    "Proton ",
    "SteamLinuxRuntime",
    "Steam Controller Configs",
    "Steamworks Shared",
    "FEX-Emu",
    "Lepton",
)

def main():
    plan_all = "--plan-all" in sys.argv[1:]
    steam_common = os.path.expanduser("~/.local/share/Steam/steamapps/common")
    if not os.path.isdir(steam_common):
        print(f"Steam library not found: {steam_common}")
        sys.exit(1)

    catalog = []
    for entry in sorted(os.listdir(steam_common)):
        if entry.startswith(SKIP_PREFIXES):
            continue
        full = os.path.join(steam_common, entry)
        if not os.path.isdir(full):
            continue
        info = detect_target(full)
        print(f"{entry}: {info.get('engine', 'Unknown')} [{info.get('backend')} -> {info.get('output')}]")
        if plan_all:
            res = subprocess.run([ORCH, "--json", full], capture_output=True, text=True)
            if res.returncode == 0:
                catalog.append(json.loads(res.stdout))

    if plan_all:
        out_path = os.path.join(BASE, "library_plan.json")
        with open(out_path, "w") as f:
            json.dump(catalog, f, indent=2)
            f.write("\n")
        print(f"Wrote {len(catalog)} entries to {out_path}")

if __name__ == "__main__":
    main()
