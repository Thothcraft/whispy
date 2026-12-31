# `utils.sync.live_speech_dedupe`

<small>`utils/sync/live_speech_dedupe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_speech_dedupe.py)</small>

Conservative lexical repeat detection for safety-WAL speech bound to a live row.

Live and sync transcribe the same audio with different wording, so the existing
exact-text/exact-range merge dedupe cannot drop a reworded repeat. There is no
reliable constant offset between WAL and live clocks, so this helper never
rewrites timestamps and never drops on time coverage alone: an incoming segment
is dropped by default only when its capture is independently proven (``verified_capture_indices``)
AND a contiguous window of canonical live segments in its time neighborhood
lexically covers every substantive incoming token.

Live windows come from at most three chronologically adjacent live segments.
Their time span is the segment's ``audio_capture_start``/``audio_capture_end``
when both are finite, otherwise the row origin plus the stored offsets — a
content window, which on a v2 pinned timeline is still a faithful capture
window. Matching is deliberately conservative: counter inclusion of every
non-filler incoming token, bounded ``difflib`` ordered-match ratios, shared
exact trigrams, and a duration ratio inside [0.5, 2.0]. Anything the bounds,
caps or thresholds cannot prove is kept.

Pure module: stdlib only.

**`MAX_MIDPOINT_DISTANCE_SECONDS`** = `1800.0`

**`MAX_INCOMING_SEGMENTS`** = `64`

**`MAX_LIVE_SEGMENTS`** = `4096`

**`MAX_CANDIDATE_SEGMENTS`** = `128`

**`MAX_WINDOWS_EVALUATED`** = `16`

**`MIN_INCOMING_TOKENS`** = `8`

**`MAX_TOKENS`** = `256`

**`MAX_CHARS`** = `4096`

**`MIN_SUBSTANTIVE_TOKENS`** = `4`

**`WINDOW_MAX_SEGMENTS`** = `3`

**`WINDOW_MAX_GAP_SECONDS`** = `15.0`

**`COVERAGE_INCOMING_RATIO`** = `0.85`

**`COVERAGE_CANDIDATE_RATIO`** = `0.75`

**`MIN_COMMON_TRIGRAMS`** = `2`

**`DURATION_RATIO_MIN`** = `0.5`

**`DURATION_RATIO_MAX`** = `2.0`

**`FILLER_TOKENS`** = `frozenset({'a', 'an', 'the', 'um', 'uh', 'er', 'hmm', 'well', 'basically', 'just', 'so', 'and', 'okay', 'ok'})`

**`PROTECTED_CORRECTIONS`** = `frozenset({'actually', 'instead', 'rather', 'correction', 'corrected', 'sorry', 'mean', 'meant'})`

**`PROTECTED_NEGATIONS`** = `frozenset({'no', 'not', 'never', 'without', 'neither', 'nor', 'cannot', 'cant', "can't", "don't", "doesn't", "didn't", "`

**`EXCLUDED_SCOPES`** = `('sync:', 'legacy-conversation:')`

**`MAX_TOTAL_SPAN_SECONDS`** = `86400.0`

**`_TOKEN_PATTERN`** = `re.compile("\\w+(?:'\\w+)*", re.UNICODE)`


## Functions

### `incoming_speech_span(segment: dict) -> Optional[tuple[float, float]]`

Finite absolute incoming speech bounds, shared with bridge observation.

### `live_speech_bounds(segment: dict, origin: float, pinned: bool) -> Optional[tuple[float, float, str]]`

Resolve capture bounds before falling back to stored content offsets.

### `pinned_audio_timeline(marker: object) -> bool`

The v2 first-audio pin marker (``audio_timeline.version == 2``).

### `eligible_live_segment(segment: dict) -> bool`

Stored sync contributions cannot serve as original live speech proof.

### `live_speech_union(live: list[dict], *, live_origin: float, live_pinned: bool) -> tuple[list[tuple[float, float]], bool]`

Eligible original-live timing union and whether every range was measured.

### `speech_overlap_seconds(incoming: list[dict], live: list[dict], *, live_origin: float, live_pinned: bool) -> Optional[float]`

Sum source speech intersecting the live timing union, or unknown.

Each source segment contributes once even when several live windows cover
it. Invalid timing cannot certify zero overlap. This never authorizes drops.

### `bounded_span_seconds(segments: list[dict]) -> float`

Sum of non-negative segment durations over finite endpoints, clamped.

Pathological offsets cannot produce NaN, infinities or runaway totals: the
result is always finite and inside [0, 86400].

### `measured_speech_seconds(segments: list[dict]) -> Optional[float]`

Unclamped append duration; invalid or over-budget timing is unknown.

### `append_alignment_method(report: dict, exact_retries: int) -> str`

Telemetry method once the safe exact-retry pass has also run.

Lexical drops keep their aggregated method; when nothing lexically dropped
but the exact-retry pass removed segments, the method is 'exact_retry'.

### `drop_exact_retries(incoming_segments: list[dict], existing_segments: list[dict]) -> tuple[list[dict], int, bool]`

Drop incoming segments that provably replay something already stored.

A segment drops only when an existing segment shares its normalized text
AND either the same rounded-2-decimal absolute range or the same non-empty
segment id. Range-only or relative-only coincidence never drops: unrelated
new speech at an occupied absolute range is retained. Non-finite or
inverted ranges and oversized text never participate on either side, so
an unreadable segment is always kept. The third return marks whether any
drop matched sync-scoped speech: that replay completes an earlier partial
sync and still owes downstream completion.

### `drop_proven_exact_retries(indexed_incoming: list[tuple[int, dict]], existing_segments: list[dict], *, verified_indices: frozenset[int] = frozenset()) -> tuple[list[dict], int, bool]`

Exact-retry pass restricted to capture-proven or same-scope evidence.

``indexed_incoming`` pairs each kept incoming segment with its original
intake index. A capture-proven index may exact-retry against all canonical
segments; an unproven one only ever compares against stored lines carrying
the identical nonempty ``sync:`` scope (file or segment-hash granularity),
so unproved live text, ranges and bare ids are never the drop authority.
More than ``MAX_LIVE_SEGMENTS`` existing or ``MAX_INCOMING_SEGMENTS``
incoming rows bounds the pools before any matching: unproven segments then
keep untouched without tokenizing.

### `drop_covered_repeats(incoming_segments: list[dict], live_segments: list[dict], *, live_origin: float, live_pinned: bool, verified_capture_indices: frozenset[int] = frozenset(), require_capture_proof: bool = True, incoming_limit: int = MAX_INCOMING_SEGMENTS, midpoint_distance_seconds: float = MAX_MIDPOINT_DISTANCE_SECONDS, require_occurrence_alignment: bool = False) -> tuple[list[dict], dict]`

Return (kept incoming segments, drop report) for one bound intake.

Only ``verified_capture_indices`` — incoming segments whose full source
frame coverage is independently proven by S1 capture evidence — may drop;
every other incoming segment is kept before any candidate work. The report
carries ``dropped_seconds``, the per-drop ``methods`` and ``repeat_only``
(every evaluated incoming segment was covered). Callers own telemetry
aggregation; nothing here mutates the inputs. Stored donor consolidation may
explicitly set ``require_capture_proof=False`` to use the same lexical rule
when WAL context is unavailable. The incoming default remains proof-gated.
Long stored pools additionally require an unambiguous placed occurrence;
local lexical proximity alone never authorizes their unproved drops.

## Internal functions

### `_tokens(text: str) -> list[str]`

### `_substantive(tokens: list[str]) -> list[str]`

### `_protected(tokens: list[str]) -> Counter`

### `_trigrams(tokens: list[str]) -> set[tuple[str, ...]]`

### `_finite(value: object) -> Optional[float]`

### `_duration(seconds_pair: tuple[float, float]) -> float`

### `_aggregate_method(methods: list[str]) -> str`

### `_zero_report() -> dict`
