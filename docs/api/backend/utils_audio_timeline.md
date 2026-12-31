# `utils.audio_timeline`

<small>`utils/audio_timeline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/audio_timeline.py)</small>

Pure audio-timeline v2 primitives.

One per-listen-socket integer capture sample cursor owns the order of decoded
PCM16 mono. Provider sends carry references to that PCM; pusher audio packets
and persisted segment offsets are projections of it. Provider timestamps are
translated through the *actual accepted provider-send spans*, never by
subtracting a wall-clock delta or extrapolating from the last callback.

Timeline projections use caller-supplied arrival observations.
``project(sample)`` is piecewise sample-linear with an
arrival-time anchor at the first accepted decoded frame and at each explicitly
observed inter-arrival hiatus; anchors are never stored as a second playback
index (stored segment and blob offsets are already projected).

Known placement-validation limits: an interval beginning exactly at the latest
accepted send's end may receive a one-sample tail before a later send reveals
a capture gap, so its placement can depend on callback order. Speech labels
come from chunk-level approximations of buffered VAD windows; a window that
straddles chunks or only covers part of a chunk can differ from the label of
the candidate's exact samples.

**`ANCHOR_GAP_SECONDS`** = `2.0`

**`MAX_ANCHORS`** = `64`

**`PROVIDER_EDGE_TOLERANCE_SECONDS`** = `0.25`

**`MAX_SEND_SPANS`** = `4096`

**`AUDIO_TIMELINE_V2`** = `2`

**`UNPLACED_SEGMENT_OFFSET`** = `-1.0`


## class `CaptureTimeline`

Integer capture sample cursor over decoded PCM16 mono output.

``accept`` is called once per successfully decoded frame with the arrival
observations; it returns the sample range the frame occupies and whether a
new anchor was recorded. ``wall`` projects a sample position onto the
server-derived wall-time axis. The clock counts decoded output samples,
not wire bytes, and never advances on invalid/empty frames.

Decorators: `dataclass`

- **`sample_rate`** = `int`
- **`next_sample`** = `int`
- **`anchors`** = `List[Tuple[int, float]]`
- **`last_monotonic`** = `Optional[float]`
- **`wall_backward_events`** = `int`
- **`compacted_below_sample`** = `Optional[int]`
- **`max_anchors`** = `int`

### `accept(self, pcm: bytes, arrival_wall: float, arrival_monotonic: float) -> Tuple[int, int, bool]`

Account one accepted decoded frame; returns (start, end, new_anchor).

### `wall(self, sample: int) -> float`

Project a capture sample position onto the wall-time axis.

### `wall_strict(self, sample: int) -> Optional[float]`

``wall`` that refuses samples whose anchors compaction evicted.

Compaction keeps the first anchor plus the most recent ones; a sample
inside a dropped interval would project from the first anchor's slope
as if the evicted hiatuses never happened. Callers that must not
guess (persistence, speaker-ID windows) use this and treat None as
"position unknowable".

### `project_window(self, start: int, end: int, *, strict: bool = True) -> Optional[Tuple[float, float]]`

Project [start, end), refusing any positive wall discontinuity.

An exclusive end at an anchor belongs to the preceding interval.
The legacy rollback mode preserves the former endpoint projection.

**Internal methods**

### `_compact_anchors(self) -> None`

## class `SendMap`

Accepted provider-audio spans for one provider connection (epoch).

Tracks ``(provider_first_sample, capture_first_sample, length_samples)``
at the provider sample rate. Provider timestamps are translated only
through spans that were actually accepted by a ``raw.send`` that returned
success; a failed send does not consume provider time, and a resend on a
new connection starts a new epoch (a new SendMap).

### `__init__(self, provider_sample_rate: int, max_spans: Optional[int] = None)`

### `span_count(self) -> int`

`@property`

### `is_evicted_provider_sample(self, sample: float) -> bool`

Whether a nonnegative point belonged to the now-evicted map prefix.

### `last_capture_sample(self) -> Optional[int]`

`@property`

Last accepted capture boundary, for text-only fallback placement.

### `last_provider_sample(self) -> Optional[int]`

`@property`

### `outside_reason(self, first: int, end: int) -> str`

Bounded geometry of an outside-send refusal, not a causal guess.

### `accepted_samples_in_capture_range(self, first: int, end: int) -> int`

Count accepted VAD output in a capture interval, excluding gated gaps.

### `accepted_provider_samples(self, first: int, end: int) -> int`

Observed provider samples inside an interval, without edge tolerance.

### `capture_run_containing(self, first: int, end: int) -> Optional[Tuple[int, int]]`

One coalesced accepted span covering [first, end), without edge tolerance.

### `point_interval(self, provider_sample: int) -> Optional[Tuple[int, int]]`

A one-sample interval for an in-span zero-duration provider point.

Some adapters emit a final word with equal endpoints. The provider
point still identifies an accepted sample; keep its text and a real
capture window without extending it into unaccepted audio.

### `add_accepted(self, provider_first_sample: int, capture_first_sample: int, length_samples: int) -> None`

### `discard_provider_from(self, first: int) -> None`

Remove a disproven suffix, including the tail of a coalesced span.

### `add_accepted_spans(self, spans: Sequence[Tuple[int, int]]) -> None`

Record consecutive pieces that the provider receives back-to-back.

### `map_sample(self, provider_sample: int) -> Optional[int]`

Translate one provider sample onto the capture timeline.

An endpoint inside a span maps linearly into it; one within the edge
tolerance past a span end clamps onto that end (the provider's own
tail buffering). ``None`` when the sample is outside every accepted
span: it belongs to audio we cannot prove was accepted.

### `capture_run_start(self, provider_sample: int) -> Optional[int]`

Stable start of the accepted capture run containing this point.

### `map_interval(self, provider_first_sample: int, provider_last_sample: int) -> Optional[Tuple[int, int]]`

Translate a provider interval to capture samples.

The start is inclusive; an exclusive end exactly at a span boundary
belongs to the preceding span, never the next send. Contributing
spans must be adjacent on both axes: a capture gap, duplicate or
reorder cannot be represented by one capture window.
Endpoints outside every accepted span (beyond edge tolerance)
reject with None rather than landing on another epoch — and so does an
interval whose two different provider times would clamp onto one
capture sample: that collapse fabricates a zero-length segment at a
span edge instead of mapping the speech, so it fails closed too.

### `minimal_tail_interval(self, provider_first_sample: int, provider_last_sample: int) -> Optional[Tuple[int, int]]`

A minimal (one-sample) window for an intentional provider tail.

A final that begins exactly at a span's end sample and ends inside the
edge tolerance is the provider's own tail accounting for audio it
buffered past our count (Modulate's ``done`` flush shape), not drift:
under clamping both of its endpoints land on the span end, so
``map_interval`` fails closed — but the interval is real speech whose
text may have no other copy. Keep it as a one-sample window on the
span's last accepted sample. An interval whose start is strictly past
the span end (arbitrary drift, the many-texts-one-float poison shape)
still maps to None.

**Internal methods**

### `_locate(self, provider_sample: int) -> Optional[Tuple[int, int, int]]`

The span containing (or within edge tolerance of) a provider sample.

## class `ProviderEpochTranslator`

One provider connection's mapping onto the capture timeline.

Created fresh for every selected socket (initial, fallback and send-path
failover). Legacy and managed callbacks wrap their segment emission with
the same translator; timestamps are converted here, before persistence,
so stored and emitted times are identical.

``project_times=False`` is the clock-only mode used for sessions whose
persistence stays legacy (AUDIO_TIMELINE_V2 off, resumed-v1, custom/multi
channel excluded earlier): provider-native segment times pass through
untouched and only the private capture interval is attached, so live
speaker ID can locate the audio on the capture clock without changing any
persisted or wire-visible field.

### `__init__(self, timeline: CaptureTimeline, provider_sample_rate: int, *, on_reject: Optional[Callable[[str], None]] = None, on_mapped: Optional[Callable[[], None]] = None, on_recover: Optional[Callable[[str], None]] = None, on_past_send: Optional[Callable[[Optional[float]], None]] = None, on_outside: Optional[Callable[[str], None]] = None, on_validation: Optional[Callable[[str, Optional[Tuple[int, int]]], None]] = None, owner_at_send: Optional[Callable[[int, int], Optional[str]]] = None, project_times: bool = True)`

### `invalidate_wire_from(self, first: int) -> None`

Discard unverified maps; delayed tokens cannot regain this suffix.

### `capture_merge_proof(self, first: int, end: int) -> Optional[CaptureWindowProof]`

Snapshot one accepted run, split at strict half-open wall hiatuses.

Coalesced send spans require adjacency on BOTH provider and capture
axes. Failed/missing sends, VAD skips and elapsed-axis holes break them.
No translator edge tolerance is used to extend this proof.

### `stitch_replayed_timestamps(self, segments: Sequence[Dict[str, Any]]) -> None`

Place replay-epoch segments on the original capture-relative axis.

``translate`` has already attached the capture span for each segment.
For clock-only persistence, projecting that span to seconds avoids a
fresh provider socket moving visible timestamps back to zero.

### `set_validation_callback(self, callback: Callable[[str, Optional[Tuple[int, int]]], None]) -> None`

### `note_accepted(self, capture_start_sample: int, length_samples: int) -> None`

Record one accepted send of contiguous capture audio.

### `project_times(self) -> bool`

`@property`

Whether translate() rewrites start/end onto the capture wall axis.

### `note_wire_audio(self, length: int, spans: Sequence[Tuple[int, int]], *, unplaceable_by_race: bool = False) -> None`

Consume actual emitted PCM; holes carry no capture or owner proof.

### `note_provider_hole(self, length: int) -> None`

Advance only the provider axis; internal padding is never wire PCM.

### `note_accepted_spans(self, spans: Sequence[Tuple[int, int]], *, provider_start: Optional[int] = None) -> None`

### `owner_for_provider_sample(self, sample: int) -> Optional[str]`

### `translate(self, segments: List[Dict]) -> List[Dict]`

Map provider-relative segment times onto absolute wall seconds.

Each input segment is copied before any field is touched and the
copies are returned: the adapter owns its dicts, and downstream
mutation (gate remap, offset rebase, enqueue key pops) must never
rewrite a provider-time field the adapter might still read after the
callback returns — comparing such a boundary against another clock
was the dev 2026-09-26 collapse.

Segments whose provider timestamps cannot be proven to fall inside
accepted send spans keep their text at a zero-duration capture anchor,
marked unplaced, never clamped onto a neighboring epoch. The same
applies to reversed intervals and intervals whose two different
provider times would collapse onto one capture sample. Two bounded
recoveries retain a provable audio position: an interval that begins
exactly at a span end and ends inside the edge tolerance (the
provider's own tail accounting) keeps a minimal one-sample window,
and zero-length points inside a send span use one real sample.
With ``project_times`` off, persistence
must stay byte-identical to the legacy behavior: zero-length and
out-of-range segments keep provider-native times with no capture
interval; non-numeric and non-finite segments follow the existing
drop policy.

**Internal methods**

### `_append_unplaced(self, translated: List[Dict], segment: Dict) -> None`

Retain text without claiming audio coverage or a speaker window.

### `_reject(self, segment: Dict, reason: str) -> None`

## Functions

### `is_audio_timeline_v2(conversation: Mapping) -> bool`

True when the conversation row carries the v2 provenance marker.

### `segment_wall_window(conversation: Mapping, start: float, end: float) -> Optional[Tuple[float, float]]`

The one coordinate conversion: conversation-relative offsets -> absolute wall seconds.

For v2 the projection is simply ``started_at + start/end`` after finite and
ordered-endpoint checks; for v1 the same formula is preserved (the legacy
frame already used started_at + offset) without promising semantic
correctness. Returns None when the conversation or the window is unusable.

### `covered_window(audio_files: Optional[Sequence], abs_start: float, abs_end: float, *, tolerance: float = COVERAGE_TOLERANCE_SECONDS) -> bool`

True only when validated ``chunk_spans`` cover ``[abs_start, abs_end)``.

A timestamp list alone never proves coverage: legacy files without spans
return False here (they are at best a candidate), and v2 files with
malformed spans fail closed the same way.

### `coverage_outcome(conversation: Mapping, start: float, end: float) -> CoverageOutcome`

Richer check for audio-linked features: never guesses ``covered``.

``covered`` requires validated span coverage of the requested window;
``missing`` when v2 spans exist but do not cover it; ``pending_upload``
when private-cloud sync is on but no audio_files have landed yet;
``no_audio`` when the conversation has no private-cloud storage at all;
``unsupported`` when the stored audio is legacy (no span metadata).

## Internal functions

### `_started_at_seconds(conversation: Mapping) -> Optional[float]`

### `_validated_chunk_spans(audio_files: Optional[Sequence]) -> Optional[List[Tuple[float, float]]]`

Union-merge the validated ``chunk_spans`` of every audio file.

Returns None when no file carries spans (legacy lists) or any span is
malformed: a malformed span fails closed rather than guessing coverage.
