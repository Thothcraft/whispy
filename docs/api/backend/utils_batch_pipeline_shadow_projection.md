# `utils.batch_pipeline.shadow_projection`

<small>`utils/batch_pipeline/shadow_projection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/shadow_projection.py)</small>

Ephemeral production projection/assignment planning on the CPU role.

This exercises the real result partitioner, incoming builder and assignment
transaction body. It does not simulate owner-chain scheduling, commit, claims,
followups or publication; those remain separate replay/runtime evidence.

**`SLOTS`** = `threading.BoundedSemaphore(3)`

**`STATUSES`** = `frozenset({'planned', 'empty', 'not_eligible', 'budget_skipped', 'busy', 'error'})`


## Functions

### `plan(item, payload, context, reader, *, decode, builder = None, assign = None)`

### `run(store, segment_id, payload)`
