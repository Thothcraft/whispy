# `utils.other.raw_audio_read`

<small>`utils/other/raw_audio_read.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/raw_audio_read.py)</small>

Require complete, verified raw coverage before retiring any PCM write.

**`_INDEX_TTL`** = `120`

**`_MAX_INDEXES`** = `128`


## Functions

### `invalidate_pack_index(bucket, uid: str, conversation_id: str)`

### `list_packs(bucket, uid: str, conversation_id: str, *, fresh = False, deadline = None, timeout = 10, max_count = 10000, strict = False, reuse_manifest_bodies = False)`

`@object_get_reader(Reader.PLAYBACK_INVENTORY)`

### `raw_chunks_for_listing(bucket, uid, conversation_id, chunks, *, enabled, include_raw = False, timeout = None, deadline = None, max_count = None, require_archive = False, list_raw = list_packs)`

Playback may fall back; independent replay proof requires a fresh complete inventory.

### `finish_audio_listing(chunks, raw_chunks, source_identity)`

### `read_pack(bucket, path: str, uid: str, download_kwargs = None, sample_rate: int = 16000, *, frames = None) -> bytes`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

### `verified_pcm_paths(bucket, uid: str, conversation_id: str, chunks, sample_rate)`

Only skip a write with full committed coverage and a capture-PCM identity proof.

### `pcm_for_span(bucket, uid: str, conversation_id: str, span, *, expected_sha256: str | None = None)`

### `pcm_for_projection(bucket, uid: str, metadata: dict, sample_rate: int)`

A framed projection points to disjoint spans, never a synthetic wall interval.

### `uncovered_raw_packs(packs: list[dict], chunks: list[dict]) -> list[dict]`

Project only uncovered raw intervals; never infer coverage from blob size.

### `select_raw_pcm(pcm: bytes, chunk: dict, sample_rate: int) -> bytes`

A listing fragment selects exact samples from the unchanged source pack.

## Internal functions

### `_gapped_unframed(metadata: dict) -> bool`

A pack the writer recorded with gaps but without a declared frame schema.

### `_custody_manifests(bucket, uid: str, conversation_id: str, *, deadline = None, timeout = 10, max_count = 10000)`

Custody manifests written beside this conversation's unframed packs.

``commit_capture`` names the manifest directory exactly like the media
directory, so one prefix listing maps every pack to its own manifest
without a per-pack list.

### `_gap_count_matches(frames: list[dict], gap_count: int) -> bool`

The writer counts a discontinuity and a retained zero-sample frame alike.

### `_read_pack(bucket, path: str, uid: str, download_kwargs = None, sample_rate: int = 16000, *, frames = None) -> bytes`

### `_decode_pack(bucket, blob, uid: str, download_kwargs, sample_rate: int, *, frames = None) -> bytes`
