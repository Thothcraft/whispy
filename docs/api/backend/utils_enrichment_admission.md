# `utils.enrichment.admission`

<small>`utils/enrichment/admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/admission.py)</small>

Shared custody admission and deferred delivery seams for enrichment workers.

## class `SyncConversationPersistenceFenced(RuntimeError)`

Conversation lifecycle rejected this worker's stale processing result.

## class `ConversationAbsorbed(RuntimeError)`

The durable redirect owns this content; no donor processing may continue.

### `__init__(self, canonical_id: str)`

## Functions

### `require_current_persistence(persisted: bool) -> None`

Turn a lifecycle fence into the worker's terminal supersession signal.

### `run_created_webhook(uid: str, conversation: Conversation) -> None`

Load the webhook surface only in the post-processing worker that uses it.
