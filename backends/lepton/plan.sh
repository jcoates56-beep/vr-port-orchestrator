#!/usr/bin/env bash
APK_PATH="$1"
if [ -z "$APK_PATH" ]; then
  echo "Usage: plan.sh <path_to_quest_apk>"
  exit 1
fi
echo "[lepton] Target APK: $APK_PATH"
echo "[lepton] Expected runtime: /vendor/etc/openxr/1/active_runtime.json"
echo "[lepton] Launch mode: --vr"
echo "[lepton] Shim check: strip unsupported vendor OpenXR extensions (1.1 -> 1.0)"
