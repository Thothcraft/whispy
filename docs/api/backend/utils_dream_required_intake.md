# `utils.dream_required_intake`

<small>`utils/dream_required_intake.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_required_intake.py)</small>

Historical required submissions enter Dream as hidden admission candidates.

Normal owner reads stay unchanged. The ordinary Dream planner and independent
verifiers compare candidates with fully read semantic neighbors. Only a
verified resolution may normalize a unique item or retain a duplicate's source
as a superseded audit row. No old submission is made visible to seek duplicates.

**`MARKER`** = `'required_intake_candidate'`


## Functions

### `candidate_allowed(item)`

### `read_control(uid, client)`

### `save_cursor(uid, before, visited)`

### `read_candidate(uid, memory_id, context)`

### `read_preparation_context(uid)`

### `assert_owner_active(uid)`

### `read_existing_inventory(uid, generation, *, db_client = None)`

Prove bounded canonical coverage; a top-k search cannot prove uniqueness.

Hidden unprocessed rows are not memories the owner already has. Any
inaccessible processed row or an over-cap inventory withholds uniqueness.
Positive duplicate decisions can still use fully read semantic neighbors.

### `async prepare(uid, seed, records, limits, source)`

Bounded, read-only candidates and neighbors in the existing pass budget.

### `validate(edit, records, *, authority = 'dream')`

### `apply(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`

## Internal functions

### `_bytes(value)`

### `_apply(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`
