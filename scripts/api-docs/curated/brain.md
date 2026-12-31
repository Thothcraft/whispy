## Architecture overview

thothcraft-brain is **the** backend of the thothcraft platform — the sensing,
inference, and app-serving service. One codebase, two deployment profiles:

- **Edge profile** — Docker deployment on a home server (the "Edge Brain").
  Receives sensor observations from room nodes over authenticated websockets,
  fuses them into the lane timeline (occupancy, presence, device activity),
  performs actuation, and serves the full API to clients on the LAN.
- **Cloud profile** — the always-on hosted deployment at
  `api.thothcraft.com`. Serves the same API surface publicly, acts as the
  device registry, and **relays** device-specific requests down to the owner's
  edge brain through the uplink tunnel.

### How the profiles coordinate

```
Phone / Mac / Linux apps
        │
        ▼
api.thothcraft.com   (cloud profile)
  • public endpoint + device registry
  • serves app-compat endpoints directly
  • relays device-bound requests downward
        │
        ▼ uplink tunnel (outbound-only, THOTH_CLOUD_URL)
Edge Brain  (home server, Docker)
  • lane timeline inference, occupancy fusion, actuation
  • ingests room nodes over the node websocket
  • serves the same API surface locally on the LAN
        ▲
        │ node websocket
Room nodes / ESP32 / wearables
```

Clients on the LAN may skip the cloud entirely and talk to the edge brain
directly; off-LAN clients go through the cloud relay. The phone pins the
relay to the `api.thothcraft.com` origin and rejects anything else.

### The brain is also the app backend

`server/v1/app_compat.py` implements the mobile/desktop app surface —
conversations, memories, action items, folders, people — with documents
stored per user so data created on any device (phone, desktop, room node)
appears in one shared history. **This supersedes the omi-style backend** in
the apps repo (see [its reference](api/backend/README.md) for why that code
still exists).

Major subsystems, by directory:

- `server/` — the FastAPI application: node ingestion, client API, app-compat
  surface, device registry, calibration, audit, auth.
- `aiagent/` — the LLM layer: context inference over the fused timeline,
  prompt construction, provider routing.
- `coordination/` — multi-node coordination: merging observations from
  several rooms into one coherent occupancy/presence picture.

The node-facing wire protocol is versioned — see the observation contract in
the [Thoth node docs](thoth/observation-contract-v1.md).
