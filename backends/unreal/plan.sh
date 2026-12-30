#!/usr/bin/env bash
GAME_DIR="$1"
if [ -z "$GAME_DIR" ]; then
  echo "Usage: plan.sh <unreal_game_dir>"
  exit 1
fi
echo "[unreal] Target Dir: $GAME_DIR"
echo "[unreal] Injection: UEVR-style (UE 4.8-5.6, Win64-Shipping)"
echo "[unreal] Stereo mode: synchronized_sequential or native_stereo"
echo "[unreal] Output: SteamVR/OpenXR via Proton (C:\\openxr\\wineopenxr64.json)"
