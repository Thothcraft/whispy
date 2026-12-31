# `utils.episodes.finalize`

<small>`utils/episodes/finalize.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/finalize.py)</small>

Episode hooks around a conversation's finalize, shared by every finalize path.

- ``close_now``: the finalize is starting. The conversation's live episode closes
  before its processing runs (``service.close_on_finalize``), so the app's next read
  shows no live episode and the next words open a new one. The durable finalizer
  calls it when a job starts; client-finalize routes call it with the request.
- ``attach_synced_at_intake``: the sync lane's intake hook. A WAL conversation
  joins the live episode covering its span the moment intake persisted it
  (``service.attach_synced_intake``), so Home folds it under the live row from
  its first appearance instead of after enrichment finishes.
- ``schedule_after_finalization``: the durable finalizer's post-processing hook
  (``service.on_conversation_finalized``: tail notes, item reconciliation) for
  the synchronous ``POST /v1/conversations`` route, run off the request path.

All are fail-open and cheap for users outside the episodes cohort. The episode
service is imported at the call, so importing a router never loads it.

## Functions

### `attach_synced_at_intake(uid: str, conversation_id: str, row: Mapping[str, Any] | None) -> str`

A sync row the moment intake persisted it joins the live episode covering it. Never raises.

``row`` is the assigned conversation document; its ``source`` may still be the
pydantic enum member at this boundary, so it is normalized to the wire value
the boundary rules compare against. The capability marker is read through the
short process cache: a batch lands many segments, and a faulting Redis must
cost one read per window, not one per segment.

### `skip_unchanged_schedule(uid, conversation_id, row, *, finalized = False, absorbed_from = None)`

Before submission; validate current visibility even with a just-read row.

### `schedule_synced_intake_attach(uid: str, conversation_id: str, row: Mapping[str, Any] | None) -> None`

Run on the episode pool; saturation queues admission with bounded producer backpressure.

### `close_now(uid: str, conversation_id: str, trigger: ProcessingTrigger, source: Any = None) -> str`

Close the conversation's live episode now. Blocking; never raises.

### `schedule_group_attachments(uid: str, conversation_ids: list[str]) -> None`

Schedule the canonical member once through the existing finalizer worker.

### `schedule_after_finalization(uid: str, conversation_id: str, trigger: ProcessingTrigger, *, row = None, inputs_changed = False) -> bool`

Return scheduling intent; only completed current proof may suppress a sync hook.

A processor's before snapshot already contains the persisted append. Equal
inputs in that pass do not prove that this append has ever finalized.

## Internal functions

### `_queue_retry(uid: str, hook, *args) -> None`

### `_after_finalization(uid: str, conversation_id: str, trigger: ProcessingTrigger) -> None`
