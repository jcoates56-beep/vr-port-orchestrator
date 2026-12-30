#!/usr/bin/env bash
GAME_DIR="$1"
if [ -z "$GAME_DIR" ]; then
  echo "Usage: plan.sh <unity_game_dir>"
  exit 1
fi
echo "[unity] Target Dir: $GAME_DIR"
echo "[unity] Loader: BepInEx or MelonLoader (UnityPlayer/GameAssembly)"
echo "[unity] Stereo mode: native_camera_rig"
echo "[unity] Output: SteamVR/OpenXR via Proton (C:\\openxr\\wineopenxr64.json)"
