# Room node daemon — API reference

The `thoth` sense-node daemon running on each room's Raspberry Pi.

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

**42 modules · 59 classes/types · 66 public functions**

## Modules

### `thoth/`

- [`thoth.ai_services`](api/iot-node/thoth_ai_services.md) — 1 classes/types, 0 functions
- [`thoth.appliances`](api/iot-node/thoth_appliances.md) — 0 classes/types, 1 functions
- [`thoth.assistant`](api/iot-node/thoth_assistant.md) — 1 classes/types, 0 functions
- [`thoth.automation`](api/iot-node/thoth_automation.md) — 1 classes/types, 0 functions
- [`thoth.calibration`](api/iot-node/thoth_calibration.md) — 0 classes/types, 6 functions
- [`thoth.context_uplink`](api/iot-node/thoth_context_uplink.md) — 1 classes/types, 1 functions
- [`thoth.discriminators`](api/iot-node/thoth_discriminators.md) — 1 classes/types, 0 functions
- [`thoth.entities`](api/iot-node/thoth_entities.md) — 1 classes/types, 0 functions
- [`thoth.estimators`](api/iot-node/thoth_estimators.md) — 2 classes/types, 0 functions
- [`thoth.events`](api/iot-node/thoth_events.md) — 1 classes/types, 0 functions
- [`thoth.files`](api/iot-node/thoth_files.md) — 1 classes/types, 1 functions
- [`thoth.gateway`](api/iot-node/thoth_gateway.md) — 2 classes/types, 0 functions
- [`thoth.integrations`](api/iot-node/thoth_integrations.md) — 1 classes/types, 0 functions
- [`thoth.mcp`](api/iot-node/thoth_mcp.md) — 0 classes/types, 1 functions
- [`thoth.mdns`](api/iot-node/thoth_mdns.md) — 1 classes/types, 0 functions
- [`thoth.metadata`](api/iot-node/thoth_metadata.md) — 1 classes/types, 0 functions
- [`thoth.observations`](api/iot-node/thoth_observations.md) — 3 classes/types, 1 functions
- [`thoth.radio_evidence`](api/iot-node/thoth_radio_evidence.md) — 1 classes/types, 0 functions
- [`thoth.room`](api/iot-node/thoth_room.md) — 1 classes/types, 1 functions
- [`thoth.spatial_config`](api/iot-node/thoth_spatial_config.md) — 0 classes/types, 3 functions
- [`thoth.task_models`](api/iot-node/thoth_task_models.md) — 2 classes/types, 5 functions
- [`thoth.tasks`](api/iot-node/thoth_tasks.md) — 1 classes/types, 0 functions
- [`thoth.voice`](api/iot-node/thoth_voice.md) — 2 classes/types, 0 functions

### `thoth/bluetooth/`

- [`thoth.bluetooth.backend`](api/iot-node/thoth_bluetooth_backend.md) — 5 classes/types, 1 functions
- [`thoth.bluetooth.gatt`](api/iot-node/thoth_bluetooth_gatt.md) — 2 classes/types, 0 functions
- [`thoth.bluetooth.known`](api/iot-node/thoth_bluetooth_known.md) — 1 classes/types, 0 functions
- [`thoth.bluetooth.pinebuds`](api/iot-node/thoth_bluetooth_pinebuds.md) — 2 classes/types, 6 functions
- [`thoth.bluetooth.pinetime`](api/iot-node/thoth_bluetooth_pinetime.md) — 2 classes/types, 3 functions
- [`thoth.bluetooth.subsystem`](api/iot-node/thoth_bluetooth_subsystem.md) — 2 classes/types, 0 functions

### `thoth/capture/`

- [`thoth.capture.manager`](api/iot-node/thoth_capture_manager.md) — 1 classes/types, 0 functions

### `thoth/cli/`

- [`thoth.cli.main`](api/iot-node/thoth_cli_main.md) — 0 classes/types, 29 functions

### `thoth/daemon/`

- [`thoth.daemon.actions`](api/iot-node/thoth_daemon_actions.md) — 2 classes/types, 0 functions
- [`thoth.daemon.brain_ws`](api/iot-node/thoth_daemon_brain_ws.md) — 1 classes/types, 0 functions
- [`thoth.daemon.service`](api/iot-node/thoth_daemon_service.md) — 1 classes/types, 0 functions

### `thoth/deployment/`

- [`thoth.deployment.manager`](api/iot-node/thoth_deployment_manager.md) — 1 classes/types, 0 functions

### `thoth/diagnostics/`

- [`thoth.diagnostics.doctor`](api/iot-node/thoth_diagnostics_doctor.md) — 0 classes/types, 1 functions

### `thoth/ipc/`

- [`thoth.ipc.client`](api/iot-node/thoth_ipc_client.md) — 2 classes/types, 0 functions

### `thoth/local_api/`

- [`thoth.local_api.server`](api/iot-node/thoth_local_api_server.md) — 4 classes/types, 0 functions

### `thoth/models/`

- [`thoth.models.registry`](api/iot-node/thoth_models_registry.md) — 2 classes/types, 0 functions

### `thoth/provisioning/`

- [`thoth.provisioning.manager`](api/iot-node/thoth_provisioning_manager.md) — 1 classes/types, 3 functions
- [`thoth.provisioning.wifi`](api/iot-node/thoth_provisioning_wifi.md) — 4 classes/types, 2 functions

### `thoth/settings/`

- [`thoth.settings.store`](api/iot-node/thoth_settings_store.md) — 1 classes/types, 1 functions
