## Architecture overview

`thoth` is the sense-node daemon running on each room's Raspberry Pi (the
"Thoth One" hardware: RPi + mmWave radar + environmental sensors, plus a
USB-attached ESP32-C6 for WiFi CSI). It is a whispy host: sensors are whispy
plugins, and the daemon wires their windows into processors and publishes the
resulting observations to the brain.

Key subsystems:

- **Daemon core** — configuration, whispy plugin lifecycle, window alignment,
  the observation pipeline.
- **`bluetooth/`** — BLE commissioning (provisioning a node over Bluetooth
  before it has WiFi credentials) and the watch/earbud BLE peripheral role.
- **Dashboard & API** — the node's local HTTP surface: health, per-source
  online status, calibration controls.
- **MQTT publisher** — optional home-automation bridge.
- **CSI ingestion** — reads the ESP32-C6 serial stream (see the
  [ESP32 firmware reference](api/esp32/README.md)) into the `whispy-sensor-csi`
  driver.

Deployment is systemd (`thoth.service`) with the code at `/home/gad/thoth` on
the Pi — see the [hardware guide](hardware/thoth-one.md).
