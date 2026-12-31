# `database.audio_timeline`

<small>`database/audio_timeline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/audio_timeline.py)</small>

Pure audio-timeline span helpers (stdlib only).

This module is deliberately import-free: ``database/`` modules (notably
``database.conversations``) need the v2 chunk-span vocabulary, but hermetic
tests exec database modules against a stubbed ``utils`` package, so the
helpers must live at this layer rather than in ``utils.audio_timeline``.
``utils.audio_timeline`` re-exports them; it owns the stateful capture-clock
primitives (CaptureTimeline, SendMap, ProviderEpochTranslator) that only the
utils/routers layers use.

**`COVERAGE_TOLERANCE_SECONDS`** = `0.001`


## Functions

### `chunk_span(chunk: Mapping) -> Optional[Dict]`

Validated v2 span metadata ('start', 'samples', 'sample_rate') or None.

### `span_blob_metadata(span: Dict) -> Dict[str, str]`

Blob metadata keys carrying one authoritative v2 span.

### `parse_span_blob_metadata(metadata: Optional[Dict]) -> Optional[Dict]`

Rehydrate a v2 span from blob metadata, or None when absent/malformed.

Only a real mapping is a metadata document: a GCS blob carries ``None`` or
a dict, and anything else (an ORM/test double answering attribute probes)
is not span evidence and must fail closed to the legacy listing behavior.

A well-formed ``v2_playback_start`` — finite and never ahead of the raw
span start, since skew normalization only moves capture starts back onto
the server clock — rides along as ``playback_start`` for playback wall
math; malformed values leave the span on the raw capture clock.

### `chunk_span_bounds(item: object) -> Optional[Tuple[float, float]]`

``(start, end)`` of one stored ``chunk_spans`` entry, or None if malformed.

Entries are ``{start, end}`` objects (Firestore cannot store nested
arrays); a ``[start, end]`` pair is accepted for in-memory callers.
Attribute-style carriers (e.g. Pydantic v2 ``BaseModel``, which does not
inherit from ``Mapping``) are read via ``.start`` / ``.end`` — this keeps
the module import-free while accepting what the write path stores.

### `span_valid(start: float, end: float) -> bool`

### `group_chunks_by_coverage(chunks: List[Dict], *, gap_threshold: float, tolerance: float = COVERAGE_TOLERANCE_SECONDS) -> List[List[Dict]]`

Group listed chunks into contiguous AudioFile parts.

v2 listings (every chunk carrying span metadata) split at actual uncovered
ends or overlaps — not just start-to-start differences; a single spanless
chunk keeps the whole listing legacy so no false coverage is claimed.

### `get_extension_for_path(path: str) -> str`

Extract the private cloud sync extension from a GCS path.

### `strip_extension(filename: str) -> str`

Strip private cloud sync extension to get the timestamp string.

Handles both single-chunk filenames (e.g. '1000.000.opus') and
batch filenames (e.g. '1000.000-1010.000.batch.bin').
