> Source: `whispy/docs/design.md` — edit there, then run `docs/tools/sync-repo-docs.sh`.

# whispy SDK — design

## Layers

```
contracts/ (JSON schema)  ← single source for every wire format
   │
packages/whispy (core): Device · Sensor · SampleStream · WindowSynchronizer ·
   WindowFeatures · Processor (rule|torchscript|fusion) · Actuator · Client
   │ entry points
   ├─ whispy-sensor-*   (dreamhat, mmwhat, csi, microphone, opencv-camera, sensehat, radio, zigbee)
   ├─ whispy-model-*    (occ, face, opencv-person, whisper-stt)
   └─ whispy-actuator-* (homeassistant, sensehat, speaker)
```

## Consumers

| Consumer | Uses |
|---|---|
| thothcraft-iot `firmware/room-node` | sensor + actuator packages on the sense node; publishes samples/features to the edge (MQTT topics in `thothcraft-iot/docs/mqtt-topics.md`) |
| thothcraft-brain (edge) | contracts, processors and model packages for fusion/inference |
| thothcraft-apps | contracts (generated TS/Dart types, e.g. `web/hub/lib/contracts.generated.ts`) |

## Key decisions

- Entry-point discovery keeps drivers independent and installable per device.
- Windows carry explicit missing/stale markers so fusion can reason about gaps
  instead of interpolating silently.
- The SDK is its own repo so nodes, brain and third parties pin one version.
- `docs/` here hosts **docs.thothcraft.com** (docsify, Vercel, root `docs`).
