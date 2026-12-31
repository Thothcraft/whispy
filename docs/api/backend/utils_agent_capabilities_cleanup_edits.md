# `utils.agent_capabilities.cleanup_edits`

<small>`utils/agent_capabilities/cleanup_edits.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/cleanup_edits.py)</small>

Validated reversible people/task/conversation cleanup through the Review journal.

**`KINDS`** = `frozenset((name for name, spec in REGISTRY.items() if spec.validation == 'validate_cleanup'))`


## Functions

### `require_unprotected_person(row)`

### `require_generated_task(row)`

### `speech(row)`

### `require_duplicate_capture(left, right, *, authority = 'dream')`

### `validate_cleanup(edit, records, *, authority = 'dream')`

### `apply_cleanup(uid, edit, records, change, key, *, expected_records = None, authority = 'dream')`

### `row_label(row)`
