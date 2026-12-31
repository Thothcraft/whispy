# `utils.agent_capabilities.transcripts`

<small>`utils/agent_capabilities/transcripts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/transcripts.py)</small>

Immutable speech with owner-scoped, encrypted correction projections.

Storage never receives projected text. The product read boundary projects text
for existing clients and exposes original_text alongside corrected text.

## Functions

### `original_fingerprint(uid, raw, indices = None)`

### `preserves_correction_anchors(original_segments, incoming_segments, corrections)`

### `entries(edit, current, *, authority, change_id)`

### `project(uid, conversation, *, firestore_client = None, read_budget: ListReadBudget | None = None)`

### `filter_projected_translations(uid, conversation)`

### `load_entries(uid, conversation_id, *, firestore_client = None, transaction = None, read_budget = None)`

Owner-scoped overlay read, including use inside a source-bind transaction.

### `apply_entries(original_segments, corrections)`

Pure projection used at both product reads and transactional admission.

### `originals(segments)`

Remove in-memory projections before any reprocessing or API persistence.
