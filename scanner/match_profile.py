#!/usr/bin/env python3
import json
import os
import sys

def match_profile(profiles_dir, target_path):
    lower_path = target_path.lower()
    for fname in sorted(os.listdir(profiles_dir)):
        if not fname.endswith(".json"):
            continue
        fpath = os.path.join(profiles_dir, fname)
        with open(fpath) as f:
            profile = json.load(f)
        app_id = str(profile.get("app_id", ""))
        name_tokens = [t for t in profile.get("name", "").lower().split() if len(t) > 3]
        if (app_id and f"/{app_id}/" in lower_path) or any(tok in lower_path for tok in name_tokens[:2]):
            return fname, profile
    return None, None

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: match_profile.py <profiles_dir> <target_path>")
        sys.exit(1)
    fname, profile = match_profile(sys.argv[1], sys.argv[2])
    if not profile:
        print("profile: none")
        sys.exit(0)
    print(f"profile: {fname} ({profile.get('name')})")
    for issue in profile.get("known_issues", []):
        print(f"issue: {issue}")
