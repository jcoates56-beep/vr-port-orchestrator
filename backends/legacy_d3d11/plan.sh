#!/usr/bin/env bash
GAME_DIR="$1"
if [ -z "$GAME_DIR" ]; then
  echo "Usage: plan.sh <legacy_d3d11_game_dir>"
  exit 1
fi
echo "[legacy_d3d11] Target Dir: $GAME_DIR"
echo "[legacy_d3d11] Hook Template: MinHook + IDXGISwapChain::Present + eventPlayerCalcView"
echo "[legacy_d3d11] Stereo mode: aer_or_swapchain_fallback"
echo "[legacy_d3d11] Output: SteamVR/OpenXR via Proton (C:\\openxr\\wineopenxr64.json)"
