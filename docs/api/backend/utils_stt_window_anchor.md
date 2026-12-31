# `utils.stt.window_anchor`

<small>`utils/stt/window_anchor.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/window_anchor.py)</small>

Sentence-anchored growing windows for live TDT.

nvidia/parakeet-tdt-0.6b-v3 returns empty text when a clip starts mid-utterance.
Posting [anchor, now] and re-anchoring at the last *emitted* sentence keeps the
next POST on a sentence boundary — the case the model handles.

**`DEFAULT_PACE_SECONDS`** = `15.0`

**`DEFAULT_MAX_CONTEXT_SECONDS`** = `24.0`

**`PACE_MIN_SECONDS`** = `1.0`

**`PACE_MAX_SECONDS`** = `15.0`

**`MAX_CONTEXT_MIN_SECONDS`** = `6.0`

**`MAX_CONTEXT_MAX_SECONDS`** = `30.0`

**`LEAD_IN_SECONDS`** = `0.3`

**`SILENCE_FLUSH_SECONDS`** = `1.5`

**`IDLE_FLUSH_SECONDS`** = `2.0`

**`TRAILING_COMPLETE_GAP_SECONDS`** = `1.2`

**`TERMINAL_PUNCTUATION`** = `'.?!。？！'`

**`LOOP_MIN_REPEATS`** = `3`

**`LOOP_MAX_NGRAM`** = `6`


## class `RawSegment`

Decorators: `dataclass(frozen=True)`

- **`text`** = `str`
- **`start`** = `float`
- **`end`** = `float`

## class `WindowDecision`

Decorators: `dataclass(frozen=True)`

- **`emit`** = `tuple[RawSegment, ...]`
- **`new_anchor`** = `float | None`
- **`forced_cut`** = `bool`

## Functions

### `clamp_pace_seconds(value: float) -> float`

### `clamp_max_context_seconds(value: float) -> float`

### `read_pace_seconds() -> float`

### `read_max_context_seconds() -> float`

### `buffer_cap_seconds(pace: float, max_context: float) -> float`

### `collapse_decoder_loops(text: str) -> tuple[str, int]`

Collapse any 2-6 word phrase repeated 3+ times back to back into one copy.

### `is_terminal_sentence(segment: RawSegment) -> bool`

### `is_trailing_complete(segment: RawSegment, duration: float) -> bool`

### `parse_tdt_segments(data: dict[str, Any], duration: float) -> list[RawSegment]`

### `decide_window(segments: list[RawSegment], duration: float, max_context: float, *, force: bool, pause: bool = False, empty_cap_slide: float = 0.0, min_cap_progress: float = 0.0, force_replay_cut: bool = False) -> WindowDecision`

## Internal functions

### `_loop_key(token: str) -> str`

### `_held_emit(segments: list[RawSegment], duration: float, *, pause: bool) -> list[RawSegment]`

### `_read_clamped(name: str, default: float, clamp: Callable[[float], float]) -> float`
