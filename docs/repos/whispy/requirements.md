> Source: `whispy/docs/requirements.md` — edit there, then run `docs/tools/sync-repo-docs.sh`.

# whispy SDK — requirements

whispy is the thothcraft programmable-sensing SDK: the versioned contracts
(Device, Sensor, Sample, Window, Prediction, Action, ModelManifest,
Deployment, Capture, Context*) plus drivers, processors and actuators that
every node and brain build on.

## Functional requirements

| ID | Requirement |
|---|---|
| WSP-F1 | Define versioned JSON-schema contracts (`contracts/schemas/*.schema.json`) shared by iot, brain and apps; fixtures in `contracts/fixtures` |
| WSP-F2 | Pluggable sensor drivers discovered via Python entry points (`whispy.sensors`); each driver is its own package `whispy-sensor-*` |
| WSP-F3 | Non-blocking `SampleStream` ingestion; a slow sensor never stalls the loop |
| WSP-F4 | `WindowSynchronizer` cuts aligned windows across sensors with explicit missing/stale markers |
| WSP-F5 | Processors (`rule`, `torchscript`, `fusion`) turn a window into a `Prediction`; model packages `whispy-model-*` (occupancy, face, opencv-person, whisper-stt) |
| WSP-F6 | Actuators (`whispy-actuator-*`: Home Assistant, Sense HAT, speaker, webhook) return explicit `ActionResult`s — never fake success |
| WSP-F7 | `whispy.Client` reaches remote devices, models and deployments through the brain (edge first, cloud relay fallback) |
| WSP-F8 | Hardware packages: dreamhat & mmwhat radar, ESP32 CSI, microphone, OpenCV camera, Sense HAT, radio (Wi-Fi/BLE scan), Zigbee |

## Non-functional requirements

| ID | Requirement |
|---|---|
| WSP-N1 | Core `whispy` package is pure Python with minimal deps; heavy deps (torch, opencv) only in the packages that need them |
| WSP-N2 | Contracts are append-only within a major version; breaking change ⇒ new `vN` schema |
| WSP-N3 | Runs on Raspberry Pi (arm64), x86 Linux, macOS, Windows; Python ≥ 3.10 |
| WSP-N4 | Each package installable standalone: `pip install "git+https://github.com/Thothcraft/whispy#subdirectory=packages/<pkg>"` |
| WSP-N5 | Drivers degrade honestly when hardware is absent (report unavailable, never synthesize data outside fixtures) |
| WSP-N6 | Open source (see `LICENSE`) |
