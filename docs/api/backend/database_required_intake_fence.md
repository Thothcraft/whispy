# `database.required_intake_fence`

<small>`database/required_intake_fence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/required_intake_fence.py)</small>

Transactional source-revision fence for required audio-derived admission.

## class `RequiredIntakeSourceChanged(RuntimeError)`

## Functions

### `source_scope(uid, revisions, *, completion_id = None, backlog = False, processing_id = None)`

`@contextmanager`

### `assert_account_active(uid, transaction, client)`

Pre-provider fence as well as a transaction read for metadata writes.

### `assert_current(uid, transaction, client)`
