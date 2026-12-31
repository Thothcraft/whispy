# `utils.batch_pipeline.record_wal_handoff`

<small>`utils/batch_pipeline/record_wal_handoff.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_wal_handoff.py)</small>

Exact original WAL custody before any decoder or negative coverage memo.

**`MAX_FILES`** = `20`

**`MAX_FILE_BYTES`** = `16 * 1024 * 1024`

**`MAX_BUNDLE_BYTES`** = `160 * 1024 * 1024`

**`MAX_FRAMES`** = `200000`


## Functions

### `inspect_files(paths)`

### `retain_original(uid, cid, entry, path, protection, client, namespace, fence)`

### `async handoff(*, store, uid, cid, paths, source, device)`
