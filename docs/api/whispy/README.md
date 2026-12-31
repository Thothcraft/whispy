# whispy SDK — API reference

Hardware abstraction SDK: sensor/actuator drivers, streams, processors, ML models.

## Architecture overview

whispy is the hardware-abstraction SDK every Thothcraft sensing node is built
on. It provides a uniform plugin model across four domains:

- **Sensors** (`whispy-sensor-*`) — camera, microphone, CSI, mmWave radar,
  environmental HATs. A sensor adapter *discovers* physically present devices
  and yields **descriptors**; connecting a descriptor returns a **handle**
  that streams timestamped samples.
- **Streams & windows** — raw sensor samples are clipped into aligned time
  windows, the unit every downstream processor consumes.
- **Processors** (`whispy-model-*`) — turn windows into observations:
  person detection (`whispy-model-opencv-person`), face identity
  (`whispy-model-face`), occupancy fusion (`whispy-model-occ`), speech-to-text
  (`whispy-model-whisper-stt`).
- **Actuators** (`whispy-actuator-*`) — the reverse direction: speakers,
  Home Assistant entities, Sense HAT LEDs. Same adapter/descriptor/handle
  shape as sensors.

The core contracts — `SensorAdapter`, `SensorHandle`, `ActuatorAdapter`,
`ActuatorCommand`, window types — live in the `whispy` package itself; every
`whispy-sensor-*`/`whispy-model-*`/`whispy-actuator-*` distribution is a
separately installable plugin implementing them. The room-node daemon
([reference](api/iot-node/README.md)) hosts these plugins, and the ESP32 CSI
firmware ([reference](api/esp32/README.md)) is the radio front-end feeding the
`whispy-sensor-csi` driver.

## Reading order

Start with the core `whispy` package (`whispy.whispy` modules below), then the
sensor family matching your hardware, then `whispy-model-occ` for how
multi-sensor occupancy fusion is implemented.

**67 modules · 149 classes/types · 89 public functions**

## Modules

### `whispy-actuator-homeassistant/whispy_actuator_homeassistant/`

- [`whispy-actuator-homeassistant.whispy_actuator_homeassistant.__init__`](api/whispy/whispy-actuator-homeassistant_whispy_actuator_homeassistant_init.md) — 2 classes/types, 0 functions

### `whispy-actuator-sensehat/whispy_actuator_sensehat/`

- [`whispy-actuator-sensehat.whispy_actuator_sensehat.__init__`](api/whispy/whispy-actuator-sensehat_whispy_actuator_sensehat_init.md) — 2 classes/types, 0 functions

### `whispy-actuator-speaker/whispy_actuator_speaker/`

- [`whispy-actuator-speaker.whispy_actuator_speaker.__init__`](api/whispy/whispy-actuator-speaker_whispy_actuator_speaker_init.md) — 2 classes/types, 0 functions

### `whispy-model-face/whispy_model_face/`

- [`whispy-model-face.whispy_model_face.__init__`](api/whispy/whispy-model-face_whispy_model_face_init.md) — 2 classes/types, 0 functions
- [`whispy-model-face.whispy_model_face.basis`](api/whispy/whispy-model-face_whispy_model_face_basis.md) — 0 classes/types, 10 functions

### `whispy-model-occ/tools/`

- [`whispy-model-occ.tools.build_hier_bundle`](api/whispy/whispy-model-occ_tools_build_hier_bundle.md) — 0 classes/types, 1 functions

### `whispy-model-occ/whispy_model_occ/`

- [`whispy-model-occ.whispy_model_occ.__init__`](api/whispy/whispy-model-occ_whispy_model_occ_init.md) — 1 classes/types, 0 functions
- [`whispy-model-occ.whispy_model_occ.features`](api/whispy/whispy-model-occ_whispy_model_occ_features.md) — 0 classes/types, 7 functions
- [`whispy-model-occ.whispy_model_occ.hier`](api/whispy/whispy-model-occ_whispy_model_occ_hier.md) — 2 classes/types, 8 functions
- [`whispy-model-occ.whispy_model_occ.resampler`](api/whispy/whispy-model-occ_whispy_model_occ_resampler.md) — 0 classes/types, 2 functions

### `whispy-model-opencv-person/whispy_model_opencv_person/`

- [`whispy-model-opencv-person.whispy_model_opencv_person.__init__`](api/whispy/whispy-model-opencv-person_whispy_model_opencv_person_init.md) — 1 classes/types, 0 functions

### `whispy-model-whisper-stt/whispy_model_whisper_stt/`

- [`whispy-model-whisper-stt.whispy_model_whisper_stt.__init__`](api/whispy/whispy-model-whisper-stt_whispy_model_whisper_stt_init.md) — 1 classes/types, 0 functions

### `whispy-sensor-csi/whispy_sensor_csi/`

- [`whispy-sensor-csi.whispy_sensor_csi.__init__`](api/whispy/whispy-sensor-csi_whispy_sensor_csi_init.md) — 4 classes/types, 1 functions
- [`whispy-sensor-csi.whispy_sensor_csi.observations`](api/whispy/whispy-sensor-csi_whispy_sensor_csi_observations.md) — 0 classes/types, 1 functions

### `whispy-sensor-dreamhat/whispy_sensor_dreamhat/`

- [`whispy-sensor-dreamhat.whispy_sensor_dreamhat.__init__`](api/whispy/whispy-sensor-dreamhat_whispy_sensor_dreamhat_init.md) — 2 classes/types, 0 functions

### `whispy-sensor-microphone/whispy_sensor_microphone/`

- [`whispy-sensor-microphone.whispy_sensor_microphone.__init__`](api/whispy/whispy-sensor-microphone_whispy_sensor_microphone_init.md) — 2 classes/types, 0 functions

### `whispy-sensor-mmwhat/whispy_sensor_mmwhat/`

- [`whispy-sensor-mmwhat.whispy_sensor_mmwhat.__init__`](api/whispy/whispy-sensor-mmwhat_whispy_sensor_mmwhat_init.md) — 2 classes/types, 0 functions
- [`whispy-sensor-mmwhat.whispy_sensor_mmwhat.driver`](api/whispy/whispy-sensor-mmwhat_whispy_sensor_mmwhat_driver.md) — 1 classes/types, 0 functions
- [`whispy-sensor-mmwhat.whispy_sensor_mmwhat.dsp`](api/whispy/whispy-sensor-mmwhat_whispy_sensor_mmwhat_dsp.md) — 0 classes/types, 5 functions

### `whispy-sensor-opencv-camera/whispy_sensor_opencv_camera/`

- [`whispy-sensor-opencv-camera.whispy_sensor_opencv_camera.__init__`](api/whispy/whispy-sensor-opencv-camera_whispy_sensor_opencv_camera_init.md) — 2 classes/types, 0 functions

### `whispy-sensor-radio/whispy_sensor_radio/`

- [`whispy-sensor-radio.whispy_sensor_radio.__init__`](api/whispy/whispy-sensor-radio_whispy_sensor_radio_init.md) — 2 classes/types, 3 functions

### `whispy-sensor-sensehat/whispy_sensor_sensehat/`

- [`whispy-sensor-sensehat.whispy_sensor_sensehat.__init__`](api/whispy/whispy-sensor-sensehat_whispy_sensor_sensehat_init.md) — 2 classes/types, 0 functions

### `whispy-sensor-zigbee/whispy_sensor_zigbee/`

- [`whispy-sensor-zigbee.whispy_sensor_zigbee.__init__`](api/whispy/whispy-sensor-zigbee_whispy_sensor_zigbee_init.md) — 2 classes/types, 0 functions

### `whispy/whispy/`

- [`whispy.whispy.actuators.base`](api/whispy/whispy_whispy_actuators_base.md) — 4 classes/types, 3 functions
- [`whispy.whispy.actuators.commands`](api/whispy/whispy_whispy_actuators_commands.md) — 7 classes/types, 0 functions
- [`whispy.whispy.actuators.device`](api/whispy/whispy_whispy_actuators_device.md) — 1 classes/types, 1 functions
- [`whispy.whispy.actuators.home_assistant`](api/whispy/whispy_whispy_actuators_home_assistant.md) — 1 classes/types, 0 functions
- [`whispy.whispy.actuators.lan`](api/whispy/whispy_whispy_actuators_lan.md) — 1 classes/types, 0 functions
- [`whispy.whispy.actuators.notification`](api/whispy/whispy_whispy_actuators_notification.md) — 1 classes/types, 0 functions
- [`whispy.whispy.actuators.webhook`](api/whispy/whispy_whispy_actuators_webhook.md) — 1 classes/types, 0 functions
- [`whispy.whispy.automation`](api/whispy/whispy_whispy_automation.md) — 1 classes/types, 4 functions
- [`whispy.whispy.beacons`](api/whispy/whispy_whispy_beacons.md) — 0 classes/types, 1 functions
- [`whispy.whispy.capture`](api/whispy/whispy_whispy_capture.md) — 1 classes/types, 1 functions
- [`whispy.whispy.cloud.client`](api/whispy/whispy_whispy_cloud_client.md) — 1 classes/types, 0 functions
- [`whispy.whispy.cloud.context`](api/whispy/whispy_whispy_cloud_context.md) — 1 classes/types, 0 functions
- [`whispy.whispy.cloud.devices`](api/whispy/whispy_whispy_cloud_devices.md) — 1 classes/types, 0 functions
- [`whispy.whispy.cloud.faces`](api/whispy/whispy_whispy_cloud_faces.md) — 1 classes/types, 0 functions
- [`whispy.whispy.cloud.thoth`](api/whispy/whispy_whispy_cloud_thoth.md) — 2 classes/types, 0 functions
- [`whispy.whispy.compute`](api/whispy/whispy_whispy_compute.md) — 0 classes/types, 2 functions
- [`whispy.whispy.conformance`](api/whispy/whispy_whispy_conformance.md) — 0 classes/types, 3 functions
- [`whispy.whispy.contracts`](api/whispy/whispy_whispy_contracts.md) — 34 classes/types, 0 functions
- [`whispy.whispy.datasets.__init__`](api/whispy/whispy_whispy_datasets_init.md) — 1 classes/types, 0 functions
- [`whispy.whispy.descriptors`](api/whispy/whispy_whispy_descriptors.md) — 0 classes/types, 2 functions
- [`whispy.whispy.devices.base`](api/whispy/whispy_whispy_devices_base.md) — 2 classes/types, 0 functions
- [`whispy.whispy.devices.local`](api/whispy/whispy_whispy_devices_local.md) — 7 classes/types, 2 functions
- [`whispy.whispy.devices.remote`](api/whispy/whispy_whispy_devices_remote.md) — 4 classes/types, 0 functions
- [`whispy.whispy.discriminators`](api/whispy/whispy_whispy_discriminators.md) — 6 classes/types, 2 functions
- [`whispy.whispy.errors`](api/whispy/whispy_whispy_errors.md) — 9 classes/types, 0 functions
- [`whispy.whispy.geo`](api/whispy/whispy_whispy_geo.md) — 0 classes/types, 1 functions
- [`whispy.whispy.integrations.registry`](api/whispy/whispy_whispy_integrations_registry.md) — 1 classes/types, 0 functions
- [`whispy.whispy.minutes`](api/whispy/whispy_whispy_minutes.md) — 0 classes/types, 4 functions
- [`whispy.whispy.models.registry`](api/whispy/whispy_whispy_models_registry.md) — 1 classes/types, 3 functions
- [`whispy.whispy.models.runner`](api/whispy/whispy_whispy_models_runner.md) — 1 classes/types, 3 functions
- [`whispy.whispy.plugins`](api/whispy/whispy_whispy_plugins.md) — 2 classes/types, 1 functions
- [`whispy.whispy.processors.base`](api/whispy/whispy_whispy_processors_base.md) — 2 classes/types, 1 functions
- [`whispy.whispy.processors.fusion`](api/whispy/whispy_whispy_processors_fusion.md) — 1 classes/types, 0 functions
- [`whispy.whispy.processors.rules`](api/whispy/whispy_whispy_processors_rules.md) — 3 classes/types, 0 functions
- [`whispy.whispy.processors.torchscript`](api/whispy/whispy_whispy_processors_torchscript.md) — 1 classes/types, 0 functions
- [`whispy.whispy.sensors.base`](api/whispy/whispy_whispy_sensors_base.md) — 7 classes/types, 6 functions
- [`whispy.whispy.sensors.fixture`](api/whispy/whispy_whispy_sensors_fixture.md) — 1 classes/types, 0 functions
- [`whispy.whispy.sensors.radar.example2`](api/whispy/whispy_whispy_sensors_radar_example2.md) — 3 classes/types, 5 functions
- [`whispy.whispy.sensors.system.telemetry`](api/whispy/whispy_whispy_sensors_system_telemetry.md) — 1 classes/types, 0 functions
- [`whispy.whispy.snapshot`](api/whispy/whispy_whispy_snapshot.md) — 0 classes/types, 1 functions
- [`whispy.whispy.streams.__init__`](api/whispy/whispy_whispy_streams_init.md) — 2 classes/types, 0 functions
- [`whispy.whispy.synchronization.__init__`](api/whispy/whispy_whispy_synchronization_init.md) — 1 classes/types, 0 functions
- [`whispy.whispy.textual`](api/whispy/whispy_whispy_textual.md) — 2 classes/types, 4 functions
- [`whispy.whispy.windows.__init__`](api/whispy/whispy_whispy_windows_init.md) — 1 classes/types, 1 functions
