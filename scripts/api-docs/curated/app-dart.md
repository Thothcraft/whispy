## Architecture overview

The Flutter companion app (Android/iOS) is the owner's window into the
platform: it renders the lane timeline fused by the edge brain, hosts the
companion workspace, manages wearable devices (PineTime watch, omi necklace),
and captures the owner's side of conversations.

Major layers under `lib/`:

- **`thoth/`** — the thothcraft-specific surface: edge timeline home, lane
  events, watch DFU (firmware updates over BLE), device pairing, the gateway
  client that reaches the owner's brain through the cloud relay.
- **`pages/`** — top-level app screens (home, conversations, memories,
  settings) and their widgets.
- **`services/`** — capture, BLE, microphone arbitration, sync, auth. Capture
  ownership is documented in `services/capture/OWNERSHIP.md` in the repo.
- **`backend/`** — HTTP/WebSocket client layer for the cloud backend,
  including the typed API-result migration described in
  `backend/http/API_RESULTS.md`.
- **`providers/`** — state management.
- **`models/`** — data classes shared across layers.

Generated code (`gen/`, `l10n/`, `*.g.dart`) is excluded from this reference —
it is machine-produced by build_runner/gen-l10n and carries no hand-written
logic.
