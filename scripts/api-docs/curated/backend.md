## Architecture overview

The FastAPI cloud backend powers the apps: conversation ingestion and
transcription, memory extraction, chat with tool use, sync, subscriptions, and
the MCP surfaces. It is organized in four layers:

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

Subservices (separately deployed, not in this reference): `pusher` (realtime
distribution), `diarizer` (speaker embeddings), `llm-gateway` (managed LLM
lanes), `parakeet`/`nllb_translation` (GPU services).
