#!/usr/bin/env python3
import json
import os
import sys
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
plan_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "library_plan.json")

with open(plan_path) as f:
    entries = json.load(f)

engines = Counter(e["detection"].get("engine", "Unknown") for e in entries)
backends = Counter(e["backend"]["key"] for e in entries)
matched = [e["detection"]["target"] for e in entries if e.get("profile", {}).get("file")]

print(f"Total entries: {len(entries)}")
print("Engines:", dict(engines))
print("Backends:", dict(backends))
print("Matched profiles:", matched if matched else "none")
