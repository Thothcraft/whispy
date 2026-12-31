# `utils.provider_stt_tasks`

<small>`utils/provider_stt_tasks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/provider_stt_tasks.py)</small>

Cloud Tasks wakes for the provider-STT outbox (contract (a) TaskEdge ``provider-stt``).

Kept outside ``database/outbox*.py`` and ``utils/batch_pipeline/**``, which may not read the environment
(contract (c) invariant 3). The task body is the route's strict shape ``{"kind", "row_id", "wake_token"}``.

**`ROUTE`** = `'/v2/batch-pipeline/provider-stt/run'`


## Functions

### `create_wake(row_id: str, wake_token: str, *, due_at: float) -> None`
