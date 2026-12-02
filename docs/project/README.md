# thothcraft — project overview

thothcraft is an open-source, local-first ambient computing platform: rooms
and wearables sense the physical world, a private **edge brain** at home
reasons over it, and every client (phone, desktop, web) gives you chat,
a physical + digital timeline, tasks and files — with the cloud reduced to
identity and remote reach.

## Repositories

| Repo | Scope | Docs |
|---|---|---|
| [thothcraft-apps](https://github.com/Thothcraft/thothcraft-apps) (private) | All clients: Android/iOS (Flutter), Windows/Linux (Electron), macOS (Swift), web hub (Next.js) | [requirements](repos/apps/requirements.md) · [design](repos/apps/design.md) |
| [thothcraft-iot](https://github.com/Thothcraft/thothcraft-iot) | Room sense nodes (RPi), ESP32 CSI, watch, earbuds, necklace firmware, golden RPi image | [requirements](repos/iot/requirements.md) · [design](repos/iot/design.md) |
| [thothcraft-brain](https://github.com/Thothcraft/thothcraft-brain) | Cloud brain (auth, accounts, relay) + edge brain (data, AI, files, automations) | [requirements](repos/brain/requirements.md) · [design](repos/brain/design.md) |
| [whispy](https://github.com/Thothcraft/whispy) | Sensing SDK: contracts, drivers, processors, actuators; hosts these docs | [requirements](repos/whispy/requirements.md) · [design](repos/whispy/design.md) |
| [website](https://github.com/Thothcraft/website) | thothcraft.com marketing + downloads | — |

Project-level: [requirements](project/requirements.md) · [design](project/design.md).

## Products

| Product | What |
|---|---|
| **Room node** (`thoth-<name>`) | Raspberry Pi 5 sense node: radar, CSI (ESP32), BLE, mic, camera |
| **Edge brain** | Mini PC (30+ GB RAM) running the private stack |
| **thothWatch** | PineTime — IMU + heart rate |
| **thothBuds** | PineBuds — wear state, audio |
| **omi necklace** | omi CV1 pendant — audio recording only (the only "omi"-named product) |
| **thothcraft apps** | Home · Timeline · Tasks · Files · Devices · Context |
