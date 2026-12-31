# `utils.other.audio_chunk_replay`

<small>`utils/other/audio_chunk_replay.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/audio_chunk_replay.py)</small>

Bounded verification of an audio payload's already-committed storage prefix.

Pure helpers only: all storage I/O arrives through the keyword-only ``bucket``
and ``list_chunks`` seams so this module never imports ``storage`` itself.

**`RECONCILE_MAX_OBJECTS`** = `64`

**`RECONCILE_MAX_BYTES`** = `64 * 1024 * 1024`

**`RECONCILE_MAX_SECONDS`** = `10.0`

**`RECONCILE_MAX_ATTEMPTS`** = `3`


## class `AudioChunkContentConflict(ValueError)`

Different bytes already occupy an immutable audio projection name.

## Functions

### `verify_frame_overlaps(uid, conversation_id, pcm, frames, sample_rate, *, bucket, list_chunks, bucket_for, receipt = None)`

`@object_get_reader(Reader.ARCHIVE_RECONCILE)`

Fresh bounded proof listing: a rebatched frame cannot replace conflicting committed spans.

### `frame_overlap_verifier(uid, conversation_id, sample_rate, bucket, list_chunks, bucket_for)`

### `reconcile_committed_prefix(uid: str, conversation_id: str, timestamp: float, data: bytes, sample_rate: int, *, require_spans: bool = False, bucket: Any, list_chunks: Callable[..., List[Dict[str, Any]]], bucket_for: Optional[Callable[[Optional[str]], Any]] = None) -> Tuple[int, List[str]]`

`@object_get_reader(Reader.ARCHIVE_RECONCILE)`

Count how many leading bytes of ``data`` are provably committed already.

``bucket_for`` resolves a listed entry's ``bucket`` key (absent = ``bucket``),
so a generation listed from the regional chunk bucket is read there.

``timestamp`` is the sender's original wire timestamp for ``data[0]``.
Returns ``(verified_prefix_bytes, committed_paths)``. A verified prefix is
bounded identity — the same anchor plus a byte-equal payload — not a
global producer id: zero proof is never permission to discard, and it
says nothing about bytes beyond what was compared.

With ``require_spans`` the proof chain uses each object's authoritative
span (start + samples + rate) on the half-open sample grid: adjacent
committed spans are reconciled across rebatching while every overlapping
PCM byte is compared. Legacy spanless storage carries zero replay
inference: ``require_spans=False`` returns ``(0, [])`` before any
listing or download, and the caller streams the payload verbatim exactly
like the literal main uploader.

Bounds: the listing is a single bounded full inventory (SDK timeout plus
caller deadline, at most 10,000 entries — a larger inventory raises and
proves nothing). At most 64 objects totaling 64 MiB of declared object
bytes are downloaded within 10 seconds; any oversize candidate rejects
before download so the byte cap is never exceeded. Transient listing or
download failure also proves nothing — zero proof keeps the retained
envelope for a verbatim resend. Reconciliation is not a commit ACK: on
the negotiated span path, unavailable proof can still cause a collision
or a duplicate store; spanless callers never reach this branch.

## Internal functions

### `_listed_generation(chunk: Mapping[str, Any]) -> Optional[int]`

### `_raw_chunk_object_pcm(bucket: Any, chunk: Mapping[str, Any], uid: str, deadline: float, max_bytes: int, sample_rate: int = 16000) -> Tuple[Optional[bytes], int]`

Decode one listed object to raw PCM under the reconciliation budget.

``max_bytes`` is the remaining reconciliation byte budget: a listed object
whose declared size exceeds it is rejected before any download so the
bounded budget can never be overshot. Returns ``(pcm, charged_bytes)``;
``pcm`` is None whenever the evidence is missing, unreadable, unpinned,
oversized, or not provably raw PCM.

### `_chunk_samples(chunk, sample_rate)`

### `_chunk_pcm(pcm, chunk, sample_rate)`

Select a span only after caching and charging its entire immutable object.

### `_span_candidate_offset(chunk: Mapping[str, Any], position: float, sample_rate: int) -> Optional[int]`
