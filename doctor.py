#!/usr/bin/env python3
import json
import os
import sys

def check_openxr_runtime():
    xr_path = os.path.expanduser("~/.config/openxr/1/active_runtime.json")
    if not os.path.isfile(xr_path):
        print(f"OpenXR runtime: missing ({xr_path})")
        return
    with open(xr_path) as f:
        data = json.load(f)
    rt = data.get("runtime", {})
    print(f"OpenXR runtime: {rt.get('name', 'unknown')} ({rt.get('library_path', 'unknown')})")

def main():
    if len(sys.argv) < 2:
        print("Usage: doctor.py <profile_json>")
        sys.exit(1)

    with open(sys.argv[1]) as f:
        profile = json.load(f)

    cfg_dir = os.path.expanduser(profile.get("config_dir", ""))
    print(f"Profile: {profile.get('name')} ({profile.get('app_id')})")
    check_openxr_runtime()
    print(f"Config dir exists: {os.path.isdir(cfg_dir)} -> {cfg_dir}")

    for fname in profile.get("override_files", []):
        fpath = os.path.join(cfg_dir, fname)
        print(f"Override {fname}: {'present' if os.path.exists(fpath) else 'missing'}")

if __name__ == "__main__":
    main()
