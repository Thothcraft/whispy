## ⚠ Status: upstream reference implementation — not independently deployed

This is the **omi-style FastAPI backend inherited** when thothcraft-apps was
forked from the upstream omi project. In the upstream architecture it is the
central cloud service (conversations, transcription, memory extraction, chat,
subscriptions). **In the thothcraft deployment it is not running anywhere** —
its role is filled by the thothcraft brain, whose `server/v1/app_compat.py`
implements the app-facing surface (see the
[brain reference](api/brain/README.md)). Clients point at
`api.thothcraft.com` (the brain cloud profile) or directly at the edge brain;
nothing in the thothcraft system deploys or routes to this codebase.

It is documented here because it remains useful reference material: the apps
repo's clients still carry omi-derived logic that speaks these API shapes, and
the brain's app-compat layer mirrors many of its endpoint contracts. Treat it
as a design reference, not a component of the running platform.

## Architecture overview (upstream design)

The FastAPI backend is organized in layers:

- **`routers/`** — one file per feature domain. The heaviest are
  `transcribe.py` (the `/v4/listen` websocket audio pipeline), `chat.py`
  (`/v2/messages` with tool use and SSE), `conversations.py`, `apps.py`
  (marketplace), and `sync.py`.
- **`services/`** — cross-cutting service orchestration.
- **`models/`** — Pydantic request/response schemas shared between routers and
  clients.
- **`utils/`** — the business logic core: `llm/` (model orchestration),
  `stt/` (speech-to-text providers), `conversations/` (ingestion and memory
  extraction), `retrieval/` (the agentic RAG pipeline), plus encryption,
  storage, auth dependencies.
- **`database/`** — persistence: Firestore document layers per domain,
  Redis caching/rate-limiting, vector search.

Subservices in the upstream design (not in this reference): `pusher`,
`diarizer`, `llm-gateway`, `parakeet`/`nllb_translation` (GPU services).
