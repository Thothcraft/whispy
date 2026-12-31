## Architecture overview

The ESP32-C6 firmware (`thoth_csi`) turns a low-cost RISC-V radio into a WiFi
channel-state-information sensor. It is built on ESP-IDF v5.5 and flashed over
USB serial.

Roles — one firmware image, selected at build/config time:

- **rx** (receiver) — the sensing node: connects to the room's WiFi, enables
  the CSI capture callback, and streams frames (amplitude/phase per subcarrier)
  over USB serial to the host Raspberry Pi.
- **tx** (transmitter) — a companion that injects known traffic so the
  receiver gets a consistent CSI stream even when the room is quiet.
- **zb** — Zigbee radio-environment variant.

Key modules:

- `app_main.c` — role selection, initialization, task startup.
- `ble_adv.c` / `ble_radio.c` — BLE radio-environment scanning alongside CSI,
  feeding the radio_env source.
- CSI callback and serial framing — the wire format the host daemon's
  `whispy-sensor-csi` driver parses.

The host-side consumer is the room node daemon
([reference](api/iot-node/README.md)); build & flash instructions live in the
[hardware guide](hardware/esp32.md).
