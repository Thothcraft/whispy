# `utils.stt.committed_words`

<small>`utils/stt/committed_words.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/committed_words.py)</small>

Bounded per-word provider timings for committed transcript coverage.

Committed proof may only cite audio the provider actually recognized as
speech: a whole-segment span also covers silence and untranscribed gaps, so
segment start/end are never evidence. Adapters record raw provider-time word
intervals with ``remember_provider_word``; the epoch translator projects them
onto capture samples with ``project_provider_words`` — zero gap fill, and any
segment that cannot supply valid disjoint word intervals abstains entirely.

**`PROVIDER_WORD_RANGES_KEY`** = `'_provider_word_ranges'`

**`PROVIDER_WORDS_ABSTAIN_KEY`** = `'_provider_words_abstain'`

**`CAPTURE_WORD_RANGES_KEY`** = `'_capture_word_ranges'`

**`MAX_WORD_RANGES`** = `256`

**`MAX_WORD_SECONDS`** = `2.0`


## Functions

### `remember_provider_word(segment: Dict[str, Any], start: Any, end: Any, text: Any) -> None`

Record one recognized provider word interval on its segment dict.

Provider word intervals are always retained for committed capture coverage.
Empty text is not evidence and is ignored. An invalid interval or a bounds overflow abstains
the whole segment: its collected ranges are dropped and a private marker
blocks any later additions.

### `project_provider_words(segment: Dict[str, Any], send_map: Any, rate: int) -> Tuple[Tuple[int, int], ...]`

Map raw provider word intervals onto capture samples, gap-preserving.

Pops the private raw fields from `segment` (a translator-owned copy) and
returns the disjoint capture-sample intervals the words provably occupy.
Every interval must lie inside the segment's own provider start/end and is
mapped independently through `send_map.map_interval` only — no point or
tail recovery and no interpolation across accepted-send discontinuities.
Only overlapping or touching mapped intervals coalesce; every positive
gap stays unproven. Anything unusable returns ().

## Internal functions

### `_seconds_pair(value: Any) -> Tuple[float, float] | None`
