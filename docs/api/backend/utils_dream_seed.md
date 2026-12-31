# `utils.dream_seed`

<small>`utils/dream_seed.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_seed.py)</small>

Bounded read-only seed: no intake, migration, materialization or control writes.

**`_SEED_SCAN_CAP`** = `64`


## Functions

### `byte_ceiling(limits)`

Serialized seed budget by size bucket; shared with the pre-scan serve path.

### `load(uid, caps)`
