#!/usr/bin/env python3
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))

def check_json(rel_path):
    full = os.path.join(BASE, rel_path)
    with open(full) as f:
        return json.load(f)

def main():
    errors = 0
    registry = check_json("backends/registry.json")
    runtime_map = check_json("output_openxr/runtime_map.json")

    for backend, cfg in registry.items():
        plan = os.path.join(BASE, "backends", backend, "plan.sh")
        if not os.path.isfile(plan) or not os.access(plan, os.X_OK):
            print(f"ERROR: missing or non-executable planner for {backend}: {plan}")
            errors += 1
        out_key = cfg.get("output_key")
        if out_key not in runtime_map:
            print(f"ERROR: backend {backend} references unknown output_key: {out_key}")
            errors += 1

    profiles_dir = os.path.join(BASE, "profiles")
    for fname in sorted(os.listdir(profiles_dir)):
        if fname.endswith(".json"):
            prof = check_json(os.path.join("profiles", fname))
            if prof.get("backend") not in registry:
                print(f"ERROR: profile {fname} references unknown backend: {prof.get('backend')}")
                errors += 1

    if errors == 0:
        print(f"OK: {len(registry)} backends, {len(runtime_map)} outputs, profiles valid.")
    sys.exit(1 if errors else 0)

if __name__ == "__main__":
    main()
