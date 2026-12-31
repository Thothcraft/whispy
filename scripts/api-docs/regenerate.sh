#!/usr/bin/env bash
# Regenerate docs/api/ from the four platform repos. See README.md.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
WHISPY="${1:?whispy path}"; BRAIN="${2:?brain path}"; IOT="${3:?iot path}"; APPS="${4:?apps path}"
GEN="$(mktemp -d)"; trap 'rm -rf "$GEN"' EXIT
mkdir -p "$GEN"
run() { echo "== $1"; shift; "$@"; }
run whispy  python3 "$HERE/extract_python.py" "$WHISPY/packages" "$GEN/whispy" https://github.com/Thothcraft/whispy/blob/main/packages
run brain   python3 "$HERE/extract_python.py" "$BRAIN" "$GEN/brain" https://github.com/Thothcraft/thothcraft-brain/blob/main "server,aiagent,coordination" ""
run iotnode python3 "$HERE/extract_python.py" "$IOT/firmware/room-node" "$GEN/iot-node" https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node "thoth" ""
run esp32   python3 "$HERE/extract_multi.py" "$IOT/firmware/esp32/firmware" "$GEN/esp32" https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/esp32/firmware c,cpp "" "" ""
run dart    python3 "$HERE/extract_multi.py" "$APPS/app/lib" "$GEN/app-dart" https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib dart "" "gen/,l10n/" ""
run swift   python3 "$HERE/extract_multi.py" "$APPS/desktop/macos/Desktop/Sources" "$GEN/app-swift" https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources swift "" "" ""
run ts      python3 "$HERE/extract_multi.py" "$APPS/desktop/windows/src" "$GEN/app-desktop-ts" https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src ts "" "" ""
run backend python3 "$HERE/extract_python.py" "$APPS/backend" "$GEN/backend" https://github.com/Thothcraft/thothcraft-apps/blob/main/backend "routers,services,models,utils,database" ""

SITE="$(cd "$HERE/../../docs" && pwd)"
assemble() { python3 "$HERE/assemble.py" "$1" "$GEN/$1" "$SITE" "$2" "$3"; }
# assemble.py resolves curated/ relative to itself
assemble whispy "whispy SDK — API reference" "Hardware abstraction SDK: sensor/actuator drivers, streams, processors, ML models."
assemble brain "Thothcraft brain (edge + cloud relay) — API reference" "The platform's backend: sensing ingestion, lane-timeline inference, coordination, app surface. Runs as edge profile (home server) and cloud profile (api.thothcraft.com relay)."
assemble iot-node "Room node daemon — API reference" "The \`thoth\` sense-node daemon running on each room's Raspberry Pi."
assemble esp32 "ESP32-C6 CSI firmware — API reference" "WiFi CSI sensing firmware (rx/tx/zb roles)."
assemble app-dart "Mobile app (Flutter) — API reference" "The companion app's Dart/Flutter codebase under \`lib/\`."
assemble app-swift "macOS desktop (Swift) — API reference" "The native macOS app under \`desktop/macos/Desktop/Sources/\`."
assemble app-desktop-ts "Windows/Linux desktop (Electron) — API reference" "The Electron client under \`desktop/windows/src/\`."
assemble backend "Apps backend (upstream omi reference) — API reference" "**Not part of the running thothcraft deployment** — see the status note below."
echo "done — docs/api regenerated"
