# `utils.conversations.transcript_repeats`

<small>`utils/conversations/transcript_repeats.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/transcript_repeats.py)</small>

Prompt-only canonical copies of independently matched batch/sync speech.

Stored text, IDs and annotations stay authoritative. This bounded projection
prefers placed batch speech and preserves uncertain repeats, novel wording and
manual/translated lines. Provider scopes are required; repetition within one
scope is never removed. It performs no IO and never authorizes audio reclaim.

**`_MAX_SEGMENTS`** = `4096`

**`_MAX_LOCAL_REFERENCES`** = `128`

**`_CLOCK_WINDOW_SECONDS`** = `45`

**`_ORIGIN`** = `datetime.fromtimestamp(0, timezone.utc)`


## Functions

### `canonical_prompt_segments(segments: Sequence[Any]) -> list[Any]`

Select existing segment objects; callers retain the complete stored source.

## Internal functions

### `_scope(row: dict) -> str`

### `_same_possible_voice(left: dict, right: dict) -> bool`

### `_exact_copy(row: dict, candidates: list[dict]) -> bool`

### `_bounds(row: Mapping[str, Any]) -> tuple[float, float] | None`
