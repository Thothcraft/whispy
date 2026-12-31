# ESP32-C6 CSI firmware — API reference

WiFi CSI sensing firmware (rx/tx/zb roles).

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

**9 modules · 8 classes/types · 88 public functions**

## Modules

### `thoth_csi/main/`

- [`thoth_csi/main/app_main.c`](api/esp32/thoth_csi_main_app_main_c.md) — 0 classes/types, 11 functions
- [`thoth_csi/main/ble_adv.c`](api/esp32/thoth_csi_main_ble_adv_c.md) — 2 classes/types, 5 functions
- [`thoth_csi/main/ble_radio.c`](api/esp32/thoth_csi_main_ble_radio_c.md) — 3 classes/types, 10 functions
- [`thoth_csi/main/net_dash.c`](api/esp32/thoth_csi_main_net_dash_c.md) — 0 classes/types, 14 functions
- [`thoth_csi/main/net_sink.c`](api/esp32/thoth_csi_main_net_sink_c.md) — 1 classes/types, 11 functions
- [`thoth_csi/main/ping_traffic.c`](api/esp32/thoth_csi_main_ping_traffic_c.md) — 2 classes/types, 10 functions
- [`thoth_csi/main/role.c`](api/esp32/thoth_csi_main_role_c.md) — 0 classes/types, 6 functions
- [`thoth_csi/main/scan_radio.c`](api/esp32/thoth_csi_main_scan_radio_c.md) — 0 classes/types, 11 functions
- [`thoth_csi/main/zb_radio.c`](api/esp32/thoth_csi_main_zb_radio_c.md) — 0 classes/types, 10 functions
