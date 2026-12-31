# `utils.batch_pipeline.diarization_gate`

<small>`utils/batch_pipeline/diarization_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/diarization_gate.py)</small>

Decide how much of a unit diarization must see. Pure; no models, no IO.

ASR already sees only padded VAD windows; diarization used to see the whole
unit, silence included. This module keeps the decision of *whether* (and on
which samples) diarization runs separate from how the GPU stage is batched:

- ``speech_regions``: the evidence diarization must cover, i.e. the union of
  unpadded VAD speech and every emitted word clock. Words always count, so a
  word ASR found in padding outside VAD still receives speaker evidence.
- ``short_single_region``: one contiguous evidence region short enough that a
  speaker change inside it is not resolvable by the diarizer anyway. The caller
  then writes the existing ``skipped_single`` result instead of running it.
- ``plan_compaction``/``compact``/``map_back``: diarize only padded speech
  regions joined by short zero gaps, then map turns back onto the original
  capture clock. Any region marked speech is retained whole.

**`SAMPLE_RATE`** = `16000`

**`PAD_SECONDS`** = `1.0`

**`JOIN_GAP_SECONDS`** = `4.0`

**`SEAM_SECONDS`** = `0.5`

**`MAX_KEPT_FRACTION`** = `0.8`

**`SHORT_SINGLE_SECONDS`** = `2.0`

**`SHORT_SINGLE_JOIN_SECONDS`** = `0.5`


## class `Compaction`

Decorators: `dataclass(frozen=True)`

- **`pieces`** = `tuple[tuple[int, int, int], ...]`
- **`original_samples`** = `int`
- **`compact_samples`** = `int`

### `kept_seconds(self) -> float`

`@property`

## Functions

### `speech_regions(speech_spans, words, duration)`

Sorted, merged (start, end) seconds of VAD speech plus word clocks.

### `short_single_region(regions, *, limit = SHORT_SINGLE_SECONDS, join = SHORT_SINGLE_JOIN_SECONDS)`

True when all evidence is one region no longer than ``limit``.

Pauses of at most ``join`` seconds (inclusive) do not split the region; a
pause strictly longer than ``join`` does.

### `plan_compaction(regions, total_samples, *, pad = PAD_SECONDS, join_gap = JOIN_GAP_SECONDS, seam = SEAM_SECONDS, max_kept_fraction = MAX_KEPT_FRACTION)`

Return a Compaction, or None when diarizing the full unit is required.

None means: no evidence (never compact speech away to nothing) or too
little audio removed to justify a second timeline.

### `compact(samples, plan, *, concatenate, zeros)`

Build the compacted waveform. Array ops are injected for testability.

### `map_back(regions, plan)`

Map compact-clock regions to original clocks; seam audio is dropped.

A region crossing a seam is split, one fragment per retained piece.
Exclusive input stays exclusive because pieces are monotonic.

### `unassigned_word_count(words, turns)`

Words overlapping no turn (a diarizer gap inside a retained piece).

## Internal functions

### `_finite_pair(start, end)`
