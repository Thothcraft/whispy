# `utils.conversations.episode_attach_key`

<small>`utils/conversations/episode_attach_key.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/episode_attach_key.py)</small>

Semantic episode input identity with a conservative WAL generation fence.

## Functions

### `content_key(row: Mapping[str, Any]) -> str | None`

None is uncertainty, never permission to skip. Include every recovery input.

assignment.assign_in_transaction increments sync_content_revision on every admitted WAL
merge, including identical text/extent. Pair that conservative fence with a
transcript/span digest, ancestry and member flags; equal revisions alone
cannot prove unchanged discard or smart-merge state.

### `memo_eligible(row)`

### `should_schedule(before, after)`

Compare snapshots, never the object the processor may mutate in place.

### `process_snapshot(row, conversation)`

### `scheduling_key(row)`

## Internal functions

### `_json(value)`
