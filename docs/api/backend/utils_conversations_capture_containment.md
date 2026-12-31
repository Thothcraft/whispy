# `utils.conversations.capture_containment`

<small>`utils/conversations/capture_containment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/capture_containment.py)</small>

Time-aligned user-utterance containment for complementary capture pairs (#3244).

The symmetric shared-speech rule requires exact flattened trigrams, so a
complementary pair whose transcripts diverge by sparse ASR substitutions can
fail to group. This detector instead aligns the smaller capture's own-voice
utterances to wall-clock-matched utterances on the other side, tolerating
scattered transcription differences while still requiring the user actually
said the same words at the same time.

Grouping is metadata only. All thresholds are deliberately conservative; this
is a heuristic, not calibrated production precision. The mode helper and the
fixed-format log line carry no transcript text, identifiers, or exception
detail.

**`MODE_ENV`** = `'CAPTURE_GROUP_CONTAINMENT_MODE'`

**`_MODES`** = `('off', 'shadow', 'on')`

**`_BASES`** = `('full', 'sampled')`

**`_REASONS`** = `('contained', 'no_user_speech', 'too_small', 'insufficient_coverage', 'timing', 'bounds_segments', 'bounds_segment_chars`

**`MAX_SEGMENTS`** = `4096`

**`MAX_SEGMENT_CHARS`** = `2048`

**`MAX_CAPTURE_CHARS`** = `524288`

**`MAX_CAPTURE_WORDS`** = `64000`

**`MAX_SEGMENT_WORDS`** = `128`

**`MAX_SEGMENT_SECONDS`** = `90.0`

**`MAX_TARGET_CANDIDATES`** = `16`

**`MAX_SMALLER_UTTERANCES`** = `32`

**`MIN_SMALLER_WORDS`** = `40`

**`MIN_UTTERANCE_WORDS`** = `8`

**`MIN_MATCHED_WORDS`** = `40`

**`MIN_DISTINCT_WORDS`** = `20`

**`MIN_MATCHED_UTTERANCES`** = `3`

**`MIN_SUPPORT_SECONDS`** = `45.0`

**`MIN_COVERAGE`** = `0.8`

**`MIN_PAIR_COVERAGE`** = `0.8`

**`MIN_SHARED_BIGRAMS`** = `2`

**`MAX_BUNDLE_SECONDS`** = `90.0`

**`MAX_BUNDLE_WORDS`** = `384`

**`MAX_BUNDLE_SPAN`** = `3`

**`MAX_TIME_SKEW_SECONDS`** = `12.0`

**`MAX_MATCHER_CALLS`** = `128`

**`MAX_COMPARED_TOKENS`** = `16384`

**`MAX_TOKEN_COMPARISONS`** = `262144`

**`MAX_BUNDLE_CHECKS`** = `4096`

**`MAX_LAYOUT_SLOP_SECONDS`** = `2.0`

**`MAX_LAYOUT_OVERLAP_FRACTION`** = `0.5`

**`_WORD`** = `re.compile("[^\\W_]+(?:'[^\\W_]+)?", re.UNICODE)`


## class `CaptureContainment`

Decorators: `dataclass(frozen=True)`

- **`would_join`** = `bool`
- **`reason`** = `str`
- **`matched_words`** = `int`
- **`smaller_words`** = `int`
- **`matched_utterances`** = `int`
- **`distinct_words`** = `int`
- **`support_seconds`** = `float`
- **`coverage`** = `float`
- **`basis`** = `str`
- **`dropped_segments`** = `int`

### `evidence(self) -> dict`

Numeric-only record; never carries transcript text or identifiers.

## class `_LayoutStats` *(internal)*

Decorators: `dataclass`

- **`dropped_segments`** = `int`

## class `_ContainmentRejected(Exception)` *(internal)*

### `__init__(self, reason: str)`

## Functions

### `capture_group_containment_mode() -> str`

### `record_capture_containment(decision: CaptureContainment, *, mode: str) -> None`

Emit the single fixed-format, content-free containment log line.

### `measure_capture_containment(first: Any, second: Any, *, mode: str = 'on') -> CaptureContainment`

Decide whether the smaller capture's user speech is contained in the other.

## Internal functions

### `_field(row: Any, name: str) -> Any`

### `_window(row: Any) -> tuple[datetime, datetime, str, Any] | None`

### `_valid_time(value: Any) -> bool`

### `_segment_track(segment: Any) -> tuple[bool, int | str | None]`

### `_in_window_segments(started_at: datetime, duration_seconds: float, ix_start: datetime, ix_end: datetime, segments: Any, *, stats: _LayoutStats) -> tuple[list[tuple[datetime, datetime, bool, tuple[str, ...], int]], int]`

Wholly-in-window text segments; raises _ContainmentRejected on the first violation.

### `_bigrams(words: tuple[str, ...]) -> set[tuple[str, str]]`

### `_ordered_match(u_words: tuple[str, ...], bundle_words: tuple[str, ...]) -> tuple[int, set[str]]`

Ordered LCS length plus the smaller-side tokens the alignment matched.

### `_match_utterances(small_user: list[tuple[datetime, datetime, tuple[str, ...], int]], target_user: list[tuple[datetime, datetime, tuple[str, ...]]]) -> tuple[int, set[str], set[tuple[str, ...]], float, float]`

Greedily pair smaller user utterances with monotonic target bundles.

### `_sample_utterances(eligible: list[tuple[datetime, datetime, tuple[str, ...]]]) -> list[tuple[datetime, datetime, tuple[str, ...], int]]`

### `_measure_capture_containment(first: Any, second: Any, *, mode: str, stats: _LayoutStats) -> CaptureContainment`
