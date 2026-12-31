## Architecture overview

thothcraft-brain is the platform's inference and coordination service. It runs
in two profiles from the same codebase:

- **Edge profile** — a Docker deployment on a home server (the "Edge Brain").
  Receives sensor observations from room nodes over authenticated websockets,
  fuses them into a timeline of lane events (occupancy, presence, device
  activity), and serves the local API clients connect to.
- **Cloud profile** — the hosted deployment at api.thothcraft.com. Relays
  between mobile/desktop clients and the owner's edge brain, syncs owner
  devices, and hosts the fleet-facing API surface.

Major subsystems, by directory:

- `server/` — the FastAPI application: node ingestion (`/v1` node websocket
  and REST), client API, device registry, calibration, audit, auth.
- `aiagent/` — the LLM layer: context inference over the fused timeline,
  prompt construction, provider routing.
- `coordination/` — multi-node coordination: how observations from several
  rooms are merged into one coherent occupancy/presence picture.

The node-facing wire protocol is versioned — see the observation contract in
the [Thoth node docs](thoth/observation-contract-v1.md).
