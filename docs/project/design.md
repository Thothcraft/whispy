# thothcraft — system design

## Topology

```
┌─ CLOUD BRAIN (Railway) ───────────────────────────────────────────┐
│ Google auth · accounts · subscriptions · device/edge registry     │
│ off-LAN relay (edge-initiated WSS tunnel) · Railway Postgres      │
└──────────────────────────────▲────────────────────────────────────┘
                               │ edge dials out (NAT-friendly)
┌─ EDGE BRAIN (mini PC, 30+ GB RAM, Docker Compose) ────────────────┐
│ Postgres+pgvector · Mosquitto MQTT · LiteLLM→Ollama/Anthropic     │
│ faster-whisper · Piper/Kokoro · fusion models · files/vault/rclone│
│ Syncthing · ntfy · Home Assistant · Playwright · SearXNG · hub    │
└──────▲────────────────▲──────────────────▲───────────────▲────────┘
       │ MQTT/HTTP      │ MQTT/HTTP        │ BLE via apps  │ HTTPS (LAN)
  room1 (RPi5)     more nodes       watch/buds/necklace   apps: android/ios/
  radar·CSI·BLE                                            win/mac/web
```

## Responsibilities

| Tier | Runs | Repo |
|---|---|---|
| Cloud brain | identity, billing, registry, relay | thothcraft-brain (`BRAIN_PROFILE=cloud`) |
| Edge brain | data store, AI, speech, fusion, files, automations, hub hosting | thothcraft-brain (`BRAIN_PROFILE=edge`) + apps `web/hub` image |
| Sense nodes | drivers, light features, actuation | thothcraft-iot `firmware/room-node` + whispy packages |
| Wearables | IMU/HR (watch), wear/audio (buds), audio capture (necklace) | thothcraft-iot `firmware/*` |
| Clients | UI, BLE pairing, local vault decryption | thothcraft-apps |

## Interfaces

| Interface | Contract | Defined in |
|---|---|---|
| Auth | Google OAuth broker + RS256 JWT, JWKS `/v1/auth/jwks.json` | brain |
| Edge registration | `POST /v1/edge/register` → node/edge token | brain |
| Relay | `wss /edge/tunnel` JSON frames | brain |
| Node events | MQTT `thoth/<node_id>/<subject>` | iot `docs/mqtt-topics.md` |
| BLE fleet | names + service UUIDs | iot `docs/ble-contract.md` |
| Data shapes | JSON schemas | whispy `contracts/` |
| Brain discovery | mDNS `_thoth-edge._tcp`, `thoth-edge.local` | apps/brain |

## Open-source stack

Ollama · LiteLLM · faster-whisper · Piper · Kokoro · PostgreSQL · pgvector ·
Mosquitto · Syncthing · rclone · ntfy · Home Assistant · Playwright · SearXNG ·
Kismet · KeePass (kdbx) · restic · KDE Connect · Flutter · Electron · Next.js ·
FastAPI · Zephyr · InfiniTime · ESP-IDF.

## Data placement

| Data | Location |
|---|---|
| Accounts, subscriptions, registry | cloud Postgres |
| Evidence, timeline, chats, memories, automations | edge Postgres (+pgvector) |
| Notes vault, password vault, drives | edge filesystem, Syncthing to clients |
| Releases (images, firmware, installers) | GitHub releases on iot / apps |

## Hosting

| Surface | Host |
|---|---|
| thothcraft.com (website) | Vercel — repo `website` |
| docs.thothcraft.com | Vercel — repo `whispy`, root `docs` |
| api.thothcraft.com (cloud brain) | Railway — repo `thothcraft-brain` |
| hub.thothcraft.com | Railway — repo `thothcraft-apps`, root `web/hub` (also runnable on edge) |
