#!/usr/bin/env python3
import json
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "scanner"))
from detect import detect_target
from match_profile import match_profile

def list_profiles():
    profiles_dir = os.path.join(BASE, "profiles")
    for fname in sorted(os.listdir(profiles_dir)):
        if not fname.endswith(".json"):
            continue
        with open(os.path.join(profiles_dir, fname)) as f:
            p = json.load(f)
        print(f"{fname}: {p.get('name')} [{p.get('backend')} -> {p.get('output')}]")

def check_runtime():
    paths = [
        "/vendor/etc/openxr/1/active_runtime.json",
        "/usr/share/openxr/1/active_runtime.json",
        os.path.expanduser("~/.config/openxr/1/active_runtime.json"),
    ]
    for p in paths:
        print(f"{p}: {'present' if os.path.exists(p) else 'missing'}")

def main():
    if len(sys.argv) < 2:
        print("Usage: orchestrate.py (--list-profiles | [--json] <game_folder_or_apk>)")
        sys.exit(1)

    if sys.argv[1] == "--list-profiles":
        list_profiles()
        return
    if sys.argv[1] == "--check-runtime":
        check_runtime()
        return

    json_mode = False
    args = sys.argv[1:]
    if args[0] == "--json":
        json_mode = True
        args = args[1:]
    if not args:
        print("Usage: orchestrate.py (--list-profiles | [--json] <game_folder_or_apk>)")
        sys.exit(1)

    target = args[0]
    info = detect_target(target)
    if "error" in info:
        print(info["error"])
        sys.exit(1)

    with open(os.path.join(BASE, "backends", "registry.json")) as f:
        backends = json.load(f)
    with open(os.path.join(BASE, "output_openxr", "runtime_map.json")) as f:
        outputs = json.load(f)

    backend_key = info["backend"]
    output_key = info["output"]
    backend_cfg = backends.get(backend_key, {})
    output_cfg = outputs.get(output_key, {})

    profiles_dir = os.path.join(BASE, "profiles")
    profile_name, profile = match_profile(profiles_dir, target)

    if json_mode:
        print(json.dumps({
            "detection": info,
            "backend": {"key": backend_key, "config": backend_cfg},
            "output": {"key": output_key, "config": output_cfg},
            "profile": {"file": profile_name, "data": profile},
        }, indent=2))
        return

    print("=== VR Port Orchestrator ===")
    print(f"Target:  {info['target']}")
    print(f"Engine:  {info.get('engine', info.get('format', 'Unknown'))}")
    print(f"Backend: {backend_key} ({backend_cfg.get('type', 'unknown')})")
    print(f"Output:  {output_key} -> {output_cfg.get('target_runtime', 'unknown')}")
    if profile:
        print(f"Profile: {profile_name} ({profile.get('name')})")
        for issue in profile.get("known_issues", []):
            print(f"Warn:    {issue}")
    print("--- Running Backend Planner ---")

    plan_script = os.path.join(BASE, "backends", backend_key, "plan.sh")
    if os.path.isfile(plan_script):
        subprocess.run([plan_script, target], check=False)
    else:
        print(f"No planner found at {plan_script}")

if __name__ == "__main__":
    main()
