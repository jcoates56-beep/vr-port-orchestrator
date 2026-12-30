# vr-port-orchestrator

Modular 3-layer VR port orchestrator targeting Steam Frame standalone:

1. **Scanner & Router Layer** (`scanner/detect.py`, `scanner/match_profile.py`, `scan_steam.py`) — detects APKs/OBBs, native VR, Unity, Unreal, and legacy D3D11/Vengeance targets.
2. **Per-Engine Injection Layer** (`backends/registry.json`, `backends/*/plan.sh`) — dispatches dry-run planners for `lepton`, `native_vr`, `unity`, `unreal`, and `legacy_d3d11`.
3. **Unified Output Layer** (`output_openxr/runtime_map.json`, `doctor.py`, `orchestrate.py`) — maps targets to OpenXR/SteamVR runtime manifests and profiles.
