# `utils.conversations.audio_placement`

<small>`utils/conversations/audio_placement.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/audio_placement.py)</small>

Shared provenance-aware placement of transcript windows onto stored audio.

Transcript segment times are conversation-relative seconds; whether they
address the stored chunks depends on how the conversation was captured. This
module is the single pure gate every audio reader shares:

- audio-timeline v2 manifests prove coverage through validated chunk spans;
- ``sync:``-scoped segments are timed by the same uploaded files that became
  the stored chunks, so their union over a window is trusted;
- every other clock — live provider scopes, ``legacy-conversation:`` donor
  scopes, this stage's own ``conversation:`` scopes, or no scope at all — is
  provisional: a caller may still cut a candidate at the provisional position,
  but only behind the mandatory transcript verification;
- an explicitly unplaced contributor or a missing/invalid origin refuses
  outright, because a wrong window is worse than none.

A returned window proves coordinates, not decoded bytes. Everything here is
pure: no environment, storage or provider access.

**`TEXT_SEARCH_PAD_SECONDS`** = `10.0`

**`TEXT_SEARCH_MAX_SECONDS`** = `32.0`

**`TEXT_ANCHOR_MIN_TOKENS`** = `5`

**`TEXT_ANCHOR_MAX_WORDS`** = `512`

**`MAX_PLACEMENT_REQUEST_SECONDS`** = `12.0`

**`_CANDIDATE_DEDUP_SECONDS`** = `0.001`

**`CAPTURE_CLOCK_TOLERANCE_SECONDS`** = `1.0`

**`CAPTURE_RETRY_MIN_SHIFT_SECONDS`** = `0.25`


## class `AudioPlacement`

Decorators: `dataclass(frozen=True)`

- **`window`** = `Optional[Tuple[float, float]]`
- **`reason`** = `str`
- **`store`** = `Optional[str]`

## class `PreparedAudioCoverage`

One-pass validated span index: merged union ``coverage`` plus merged
``ambiguity`` intervals (regions two or more distinct ``chunk_spans``
entries cover). Immutable sorted ``(start, end)`` tuples for ``bisect``.

Decorators: `dataclass(frozen=True)`

- **`validated`** = `bool`
- **`coverage`** = `Tuple[Tuple[float, float], ...]`
- **`ambiguity`** = `Tuple[Tuple[float, float], ...]`

### `covers(self, start: float, end: float) -> bool`

### `ambiguous(self, start: float, end: float) -> bool`

## Functions

### `provisional_window(conversation: Mapping[str, Any], start: float, end: float) -> Optional[Tuple[float, float]]`

### `capture_window(conversation: Mapping[str, Any], start: float, end: float, *, segments: Optional[Sequence[Mapping[str, Any]]] = None, tolerance: float = CAPTURE_CLOCK_TOLERANCE_SECONDS) -> Optional[Tuple[float, float]]`

Where the live receiver heard ``[start, end)``, when every contributor recorded it.

Legacy live text is timed from the provider stream and stored audio from chunk
arrival; reconnects and failover pull those clocks apart, so ``started_at + start``
often misses the audio. ``audio_capture_start``/``audio_capture_end`` hold the
receiver's capture-clock window for the segment. All contributors must agree on
one offset between transcript time and capture time, and keep their duration.
The result is a second candidate, not proof: the capture clock and the chunk
clock can still disagree, so callers keep their transcript verification.

### `capture_shift(conversation: Mapping[str, Any], start: float, end: float, *, segments: Optional[Sequence[Mapping[str, Any]]] = None) -> Optional[float]`

Seconds between the capture window and the legacy position, or None when either is unknown.

Verified readers cut at the legacy position first, because the capture clock and the
stored-chunk clock differ by ordinary arrival jitter. Only when that cut fails and the
capture window sits somewhere materially different is it worth one more attempt.

### `manifest_inventory(audio_files: Any) -> Optional[List[Tuple[float, Optional[Tuple[float, float]]]]]`

Expected ``(timestamp, span bounds)`` pairs, or None when malformed.

A file without ``chunk_timestamps`` contributes nothing; a file whose
``chunk_spans`` is present must pair one well-formed span per timestamp.

### `prepare_audio_coverage(audio_files: Any, *, deadline: Optional[float] = None, max_spans: Optional[int] = None) -> PreparedAudioCoverage`

Validate the manifest once and index coverage plus cross-span overlap.

Every file needs equally sized non-empty ``chunk_timestamps``/
``chunk_spans`` arrays of finite values and well-formed spans; each
timestamp/span pair is checked in one pass. A ``monotonic`` ``deadline``
or a ``max_spans`` bound stops preparation anywhere — per file, per pair,
and around the sort and sweep — and yields ``validated=False`` rather
than a partial index. The clock is only consulted when a deadline is
supplied.

### `saved_sync_window(segment: Mapping[str, Any], origin: float) -> bool`

A stored ``audio_source`` marker that still matches this segment's position.

Proof only while it describes exactly where the segment sits now: finite
ordered endpoints equal to ``origin + segment.start/end``. A rebased donor
keeps its absolute endpoints; a retimed, malformed or non-sync marker is
no evidence at all.

### `text_window_refusal(start: float, end: float) -> Optional[str]`

A bounded reason for malformed raw text endpoints, independent of audio clocks.

### `locate(conversation: Mapping[str, Any], start: float, end: float, *, segments: Optional[Sequence[Mapping[str, Any]]] = None, capture_spans: bool = False, coverage: Optional[PreparedAudioCoverage] = None) -> AudioPlacement`

Map ``[start, end)`` (conversation-relative) onto stored audio, or refuse.

``reason`` is one of ``v2`` / ``sync`` / ``capture_span`` (a window is
returned and may be trusted), ``untrusted_clock`` (no window; a
provisional candidate is the caller's risk), ``uncovered_audio`` /
``unplaced`` / ``missing_origin`` / ``invalid_window`` (no window; the
caller must not guess).

``capture_spans`` admits a live segment's receiver-recorded capture
window as trusted only when the contributors cover the requested text
window, every contributor carries complete finite ordered capture fields
whose offset and duration agree within the strict 1 ms coverage
tolerance, the whole ``audio_files`` manifest passes the v2 validator
(every chunk has a finite span paired with a timestamp), and validated
span coverage fully contains the capture window. Any gap — a spanless or
malformed manifest, an uncovered hiatus, a missing or conflicting
contributor — stays ``untrusted_clock``; a real manifest that mixes
span-bearing and legacy chunks is refused rather than half-trusted.

### `locate_in_verified_words(expected_text: str, words: Sequence[Mapping[str, Any]], duration: float, *, audio_duration: float, anchor_offset: float = 0.0) -> AudioPlacement`

Anchor ``expected_text`` inside word-timed audio, or refuse.

``words`` must be word-granular: each entry carries a ``timestamp`` pair of
seconds inside ``[0, audio_duration]`` and text holding exactly one token.
A returned window is relative to the start of the submitted audio; add the
search window's absolute start to recover wall seconds.

## Internal functions

### `_seconds(value: Any) -> Optional[float]`

### `_numeric(value: Any) -> Optional[float]`

### `_origin(conversation: Mapping[str, Any], *, allow_created_at: bool) -> Optional[float]`

### `_placed_contributor(segment: Any) -> bool`

### `_overlapping_segments(conversation: Mapping[str, Any], start: float, end: float) -> list`

### `_union_covers(contributors: Sequence[Mapping[str, Any]], start: float, end: float) -> bool`

### `_tokens(text: str) -> list`
