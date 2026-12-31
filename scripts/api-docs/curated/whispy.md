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
