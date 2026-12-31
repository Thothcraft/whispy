# `utils.agent_capabilities.tools`

<small>`utils/agent_capabilities/tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/tools.py)</small>

Typed writes through Review seams. No hard deletes or unjournaled user edits.

## Functions

### `edit_key(edit, records = None)`

### `validate_summary_edit(edit, row, *, full = False, authority = 'dream')`

### `validate_memory_hygiene(edit, records)`

### `target_authority_protected(edit, records)`

Autonomous cleanup cannot silently close owner-authored facts.

### `apply_verified_edit(uid, edit, records, *, expected_records, authority, gate_retry = False, run_started_at = None, run_id = None)`

The harness alone selects this boundary after independent verification.

User acceptance retains apply_edit. Verification never relaxes schema,
current evidence, source/account fences, or durable Undo suppression.

### `answer_spelling(uid, source, value)`

Apply the user's chosen spelling through the existing fenced Review seam.

### `proposal_record(uid, ref, snapshot)`

### `revalidate_proposal(uid, source)`

### `proposal_fences(uid, source)`

### `validate_canonical_proposal(uid, edit)`

### `proposal_label(row)`

### `vocabulary_key(term)`

### `apply_vocabulary(uid, terms, *, expected_records = None, user_accepted = False, verified = False, records = None)`

### `answer_proposal(uid, proposal, source, decision)`

### `validate_spelling(edit, records, *, authority = 'dream')`

### `validate_summary(edit, records, *, authority = 'dream')`

### `validate_task(edit, records, *, authority = 'dream')`

### `validate_hygiene(edit, records, *, authority = 'dream')`

### `validate_required_intake(edit, records, *, authority = 'dream')`

### `apply_required_intake(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`

### `validate_memory(edit, records, *, authority = 'dream')`

### `validate_entity(edit, records, *, authority = 'dream')`

### `validate_cleanup(edit, records, *, authority = 'dream')`

### `validate_edit(edit, records, *, authority = 'dream')`

### `apply_cleanup(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`

### `apply_hygiene(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`

### `apply_entity(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`

### `apply_people(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`

### `apply_memory(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`

### `patch_task(uid, edit, records, change, key, row, raw, collection, key_id, *, expected_records = None, authority = 'dream')`

### `patch_summary(uid, edit, records, change, key, row, raw, collection, key_id, *, expected_records = None, authority = 'dream')`

### `patch_spelling(uid, edit, records, change, key, row, raw, collection, key_id, *, expected_records = None, authority = 'dream')`

### `apply_edit(uid, edit, records, *, expected_records = None, authority = 'dream')`

### `apply_fields(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`

### `apply_spelling(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`

### `apply_memory_merge(uid, edit, records, change, key, row, *, expected_records = None, authority = 'dream')`

### `validate_vocabulary(term, records, *, authority = 'dream')`

### `apply_vocabulary_entry(uid, term, records, change = None, key = None, row = None, *, expected_records = None, authority = 'dream')`

## Internal functions

### `_replace_tree(value: Any, before: str, after: str) -> Any`
