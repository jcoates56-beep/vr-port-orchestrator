#!/usr/bin/env python3
import os
import sys

def _collect_files(target_dir, max_depth=2):
    found = set()
    base_depth = target_dir.rstrip(os.sep).count(os.sep)
    for root, dirs, files in os.walk(target_dir):
        depth = root.rstrip(os.sep).count(os.sep) - base_depth
        if depth >= max_depth:
            dirs[:] = []
        for name in files:
            found.add(name.lower())
    return found

def detect_target(path):
    if not os.path.exists(path):
        return {"error": f"Path not found: {path}"}

    if os.path.isfile(path) and path.lower().endswith(".apk"):
        return {
            "target": os.path.basename(path),
            "format": "Android APK (Quest/Standalone)",
            "backend": "lepton",
            "output": "openxr_lepton_shim",
        }

    files = set()
    for root, _, filenames in os.walk(path):
        for name in filenames:
            files.add(name.lower())

    if any(f.endswith(".obb") for f in files):
        return {
            "target": os.path.basename(path.rstrip("/")),
            "format": "Android OBB (Quest/Standalone)",
            "backend": "lepton",
            "output": "openxr_lepton_shim",
        }

    if "bioshockvr.dll" not in files and any(k in f for f in files for k in ("openvr_api.dll", "openxr_loader.dll", "libopenvr_api.so", "vrclient")):
        backend = "native_vr"
        engine = "Native VR (OpenXR/SteamVR)"
    elif "unityplayer.dll" in files or "gameassembly.dll" in files:
        backend = "unity"
        engine = "Unity"
    elif any(f.endswith("-win64-shipping.exe") for f in files) or any(f.endswith(".pak") for f in files):
        backend = "unreal"
        engine = "Unreal Engine 4/5"
    elif "bioshock2hd.exe" in files or "bioshockhd.exe" in files or "bioshockvr.dll" in files:
        backend = "legacy_d3d11"
        engine = "Vengeance (UE2.5 32-bit)"
    elif "d3d11.dll" in files or "dxgi.dll" in files:
        backend = "legacy_d3d11"
        engine = "Custom/Legacy D3D11"
    else:
        backend = "legacy_d3d11"
        engine = "Unknown / Fallback"

    return {
        "target": os.path.basename(path.rstrip("/")),
        "engine": engine,
        "backend": backend,
        "output": "openxr_steamvr",
    }

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: detect.py <game_folder_or_apk>")
        sys.exit(1)
    result = detect_target(sys.argv[1])
    for k, v in result.items():
        print(f"{k}: {v}")
