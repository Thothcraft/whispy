# `utils.other.audio_frame_table`

<small>`utils/other/audio_frame_table.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/audio_frame_table.py)</small>

Frame positions for immutable custody media and its PCM projections.

One object may contain disjoint capture spans. Sample offsets refer to captured
PCM concatenation, never elapsed wall time. A media upload alone is not proof.

**`FRAME_SCHEMA`** = `'audio_frames_v1'`

**`MAX_FRAMES`** = `4096`

**`MAX_MANIFEST_BYTES`** = `4 * 1024 * 1024`


## Functions

### `validate_frames(frames: list[dict], sample_rate: int, *, allow_empty: bool = False) -> int`

Validate a frame table; ``allow_empty`` admits retained zero-sample frames.

A pack whose writer did not declare ``frame_schema`` may still carry a
custody manifest. Its frames can include zero-sample rows: the producer
retained an undecodable packet as a diagnostic, and the writer counted it
as a gap. Those rows carry no audio and contribute no samples.

### `io_timeout(deadline = None, maximum = 10)`

### `resampled_samples(samples: int, rate: int, output_rate: int = 16000) -> int`

Length of audioop's whole-stream rendition, including its first sample.

### `committed_frames(bucket, blob, uid: str, *, deadline = None) -> tuple[list[dict], int]`

### `unframed_frames(bucket, blob, uid: str, manifest_path: str, *, deadline = None, metadata = None, listed_manifest = None, reuse_inventory_body = False) -> tuple[list[dict], int]`

Frame positions for a pack whose writer did not declare a frame schema.

``commit_capture`` always writes the custody manifest beside the media, but
only a framed pack records ``custody_manifest_path`` in the media metadata.
The manifest is still the writer's own record of where each captured frame
sits on the capture clock, so it is the only truthful source for a gapped
pack's internal gap positions.

### `media_name(blob_name: str, uid: str) -> str`

The writer's shared name for a raw-live pack and its custody manifest.

### `gapped_frames(bucket, blob, uid: str, *, deadline = None, metadata = None) -> tuple[list[dict], int]`

The writer's own frame positions for one gapped, unframed pack.

``commit_capture`` names the manifest directory exactly like the media
directory, so a prefix listing maps a pack to its own manifest. The pack's
internal gaps require one unambiguous manifest.

### `receipt_frames(bucket, uid: str, receipt: dict, *, deadline = None) -> tuple[list[dict], int]`

### `entries(frames: list[dict], rate: int, source: dict[str, Any], *, allow_empty: bool = False) -> list[dict]`

Walk original frames; coalesce only sample-contiguous rows, retaining every real gap.

### `has_frame_receipt(blob) -> bool`

Only actual metadata mappings can declare a framed projection.

### `projection_entries(bucket, blob, uid: str, source: dict, *, deadline = None) -> list[dict]`

### `append_projection_entries(chunks, bucket, blob, uid, entry, deadline, max_count, strict)`

## Internal functions

### `_inventory_body_size(body: bytes) -> int`

### `_listed_manifest_bytes(blob, listed, deadline, *, cache_partition: tuple[str, str] | None = None)`

Use listing metadata only when the current object still matches both versions.

### `_manifest(bucket, uid: str, path: str, generation = None, digest = None, *, deadline = None, require_frame_schema = True, listed = None, reuse_inventory_body = False) -> dict`
