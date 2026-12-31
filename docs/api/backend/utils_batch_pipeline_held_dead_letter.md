# `utils.batch_pipeline.held_dead_letter`

<small>`utils/batch_pipeline/held_dead_letter.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/held_dead_letter.py)</small>

Bounded held expiry and UTC-nightly re-drive on the serving maintenance leader.

Durable keyset cursors survive restarts. CAS transitions, not the advisory leader
lease, own correctness. No audio/storage, conversation or retention mutations.

**`PAGE_SIZE`** = `32`

**`INTERVAL_SECONDS`** = `300`

**`CURSOR_KEY`** = `'held_dead_letter'`


## class `HeldDeadLetter`

### `__init__(self, store, *, metrics = None)`

### `tick(self, now)`

**Internal methods**

### `_record(self, event)`

### `_observe_clock(self, job)`

## class `ProjectionHeldDeadLetter`

Nightly retained-receipt re-drive, including while new expiry is killed.

This is the flag-off recovery path for rows already written as held_expired.
It uses the same leader, cadence, bounded pages and checkpoint CAS as 4a.

- **`CURSOR`** = `'projection_held_dead_letter'`

### `__init__(self, store, *, metrics = None)`

### `tick(self, now)`
