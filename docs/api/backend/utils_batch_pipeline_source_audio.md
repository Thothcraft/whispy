# `utils.batch_pipeline.source_audio`

<small>`utils/batch_pipeline/source_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/source_audio.py)</small>

Authenticated reference manifests over retained audio; never copies canonical audio.

Pure decoding shared by the CPU admission coordinator and the GPU artifact reader.
Every source is owner/conversation scoped and pinned to a GCS generation. The
batch retention outbox owns only the small manifest, never the retained source.

**`MAGIC`** = `b'OMIRECORD1\n'`

**`MAX_SOURCE_BYTES`** = `256 * 1024 * 1024`

**`MAX_REFERENCES`** = `4096`


## class `InvalidRetainedManifest(ValueError)`

The stored manifest itself can never materialize; a retry reads the same bytes.

## class `RetainedPcmDigestChanged(ValueError)`

A pinned source's decoded PCM repeatedly disagrees with the manifest digest.

Raised only after an opted-in confirmation read of the same ref mismatches
again, so the disagreement is repeatable rather than one transient read.
Carries no reference, URI or bytes.

## Functions

### `batch_timing_store(references: list[dict]) -> str | None`

Only homogeneous live PCM custody references prove the batch clock.

### `decode_source(raw: bytes, ref: dict, owner_key: bytes, *, frames: list[dict] | None = None) -> bytes`

### `validate_reference(ref: dict, uid: str, conversation_id: str, allowed_buckets: set[str]) -> None`

### `read_reference(client, ref: dict, uid: str, conversation_id: str, allowed_buckets: set[str], key: bytes, *, source_metadata = False, read_budget = None, listed_source = None, frames = None) -> bytes`

`@object_get_reader(Reader.BATCH_SOURCE)`

### `materialize(body: bytes, item, fetch: Callable[[dict], bytes], *, confirm_mismatch: Callable[[dict], bytes] | None = None) -> bytes`

## Internal functions

### `_well_formed(ref: dict) -> bool`
