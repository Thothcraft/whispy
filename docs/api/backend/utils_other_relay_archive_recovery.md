# `utils.other.relay_archive_recovery`

<small>`utils/other/relay_archive_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/relay_archive_recovery.py)</small>

Bounded, generation-pinned original validation for cold playback recovery.

Only decoded frame unions become recovery candidates. The cache holds proof
metadata, never PCM, and is not custody or permission to release a producer.

**`MAX_PACK_BYTES`** = `16 * 1024 * 1024`

**`MAX_DECODED_BYTES`** = `128 * 1024 * 1024`

**`MAX_NEW_PACKS`** = `64`

**`MAX_PROOFS`** = `1024`

**`MAX_PROOF_SPANS`** = `4096`

**`PROOF_SECONDS`** = `300`


## class `ProofKey`

Decorators: `dataclass(frozen=True)`

- **`bucket`** = `str`
- **`uid`** = `str`
- **`conversation`** = `str`
- **`path`** = `str`
- **`generation`** = `int`
- **`metageneration`** = `int | None`
- **`media_digest`** = `str`
- **`frame_digest`** = `str`

## Functions

### `validated_uncovered_packs(bucket, uid, cid, chunks)`

`@object_get_reader(Reader.ARCHIVE_RECONCILE)`
