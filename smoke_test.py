#!/usr/bin/env python3
import os
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.abspath(__file__))
ORCH = os.path.join(BASE, "orchestrate.py")

def main():
    with tempfile.TemporaryDirectory() as tmp:
        apk = os.path.join(tmp, "sample_quest.apk")
        open(apk, "wb").close()

        unreal_dir = os.path.join(tmp, "SampleUE")
        os.makedirs(unreal_dir)
        open(os.path.join(unreal_dir, "Game-Win64-Shipping.exe"), "wb").close()

        unity_dir = os.path.join(tmp, "SampleUnity")
        os.makedirs(unity_dir)
        open(os.path.join(unity_dir, "UnityPlayer.dll"), "wb").close()

        d3d_dir = os.path.join(tmp, "SampleD3D")
        os.makedirs(d3d_dir)
        open(os.path.join(d3d_dir, "d3d11.dll"), "wb").close()

        for label, path in [("apk", apk), ("unreal", unreal_dir), ("unity", unity_dir), ("legacy_d3d11", d3d_dir)]:
            print(f"=== SMOKE: {label} ===")
            res = subprocess.run([ORCH, path], capture_output=True, text=True)
            print(res.stdout.strip())
            if res.returncode != 0:
                print(res.stderr.strip(), file=sys.stderr)
                sys.exit(res.returncode)

if __name__ == "__main__":
    main()
