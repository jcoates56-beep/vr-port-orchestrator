#!/usr/bin/env bash
GAME_DIR="$1"
if [ -z "$GAME_DIR" ]; then
  echo "Usage: plan.sh <native_vr_game_dir>"
  exit 1
fi
echo "[native_vr] Target Dir: $GAME_DIR"
echo "[native_vr] Mode: passthrough_runtime (no mod injection)"
echo "[native_vr] Stereo mode: native_openxr"
echo "[native_vr] Output: SteamVR/OpenXR via Proton/Runtime"
