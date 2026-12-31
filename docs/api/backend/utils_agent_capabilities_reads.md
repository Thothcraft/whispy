# `utils.agent_capabilities.reads`

<small>`utils/agent_capabilities/reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/reads.py)</small>

Owner-scoped decrypted reads; no writes or fixed planner retrieval.

**`READ_COLLECTIONS`** = `{'conversations', 'memory_items', 'memories', 'action_items', 'people', 'knowledge_nodes', 'workstreams', 'candidates'}`

**`_CONVERSATION_PREVIEW_FIELDS`** = `('id', 'created_at', 'status', 'discarded', 'deleted', 'dream_duplicate_of', 'is_locked', 'structured.title', 'structure`


## class `AgentTranscriptReadError(RuntimeError)`

A stored speech blob cannot be verified; never mistake it for empty speech.

## Functions

### `read_required_intake_candidate(uid, ref, context)`

### `unavailable_is_transient(error = None)`

### `search_hydration_unavailable(error)`

A missing, hidden, or locked row is skipped during search hydration.

HTTP 423 is the locked-conversation response from `read_record`. A direct
read records that lock as transient so settlement can retry it.

### `read_record(uid, ref, *, control_cache = None, diagnostics = None, require_available = False)`

### `preview_record(uid, ref, *, need_speakers = False)`

Bounded search hydration. Full records stay on `read_record`.

### `read_entity_record(uid, entity_id)`

## Internal functions

### `_read_memory_record(uid, key, *, require_available = False)`

Owner-visible memory, with explicit temporary unavailability for Review.

Review releases by default. Only the explicit terminal exclusions return None;
ordinary retrieval continues to omit all unavailable rows.
Store faults stay exceptions for every caller.
