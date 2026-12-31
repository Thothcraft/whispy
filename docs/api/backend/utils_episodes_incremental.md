# `utils.episodes.incremental`

<small>`utils/episodes/incremental.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/incremental.py)</small>

The cheap per-moment update and the Jev boundary question.

One call per moment: the previous compact state (a few hundred tokens) plus
that moment's new text. The earlier transcript is never re-read. The prompt is
a fixed instruction prefix followed by the volatile parts (clock, state, new
text, in that order), so providers that cache prefixes can reuse it.

Every failure is fail-open for the caller: the state stays as it was and the
conversation's own processing is untouched.

**`MIN_VERBATIM_REJECTION_WORDS`** = `10`

**`VERBATIM_OVERLAP_RATIO`** = `0.8`

**`MAX_SHORT_QUOTE_WORDS`** = `8`

**`_QUALITY_WORD`** = `re.compile("[^\\W_]+(?:['’][^\\W_]+)?", re.UNICODE)`

**`_QUOTED_TEXT`** = `re.compile('["“]([^"”\\n]+)["”]')`

**`_SPEAKER_LABEL`** = `re.compile('(?im)(?:^|[\\n;])\\s*(?:[-•*]\\s*)?(?:you|owner|others?|unknown speaker|speaker(?:\\s*[a-z0-9]+)?)\\s*:')`

**`_MOMENT_OPENING`** = `"You keep the running notes for one live episode of a person's day, as heard by their Omi.\nYou receive the episode stat`

**`_MOMENT_LEGACY_LANGUAGE`** = `'- Write in the language the people speak. Be concrete: names, places, numbers, decisions.\n'`

**`_MOMENT_RULES`** = `NOTE_QUALITY_RULES + '- "bullets": the whole episode so far, at most 8 short lines, newest information folded in, oldest`

**`PROMPT_PREFIX`** = `_MOMENT_OPENING + _MOMENT_LEGACY_LANGUAGE + _MOMENT_RULES`

**`BOUNDARY_QUESTION`** = `'same_occasion'`


## class `MomentText`

Decorators: `dataclass(frozen=True)`

- **`text`** = `str`
- **`words`** = `int`
- **`voice_order`** = `tuple[str, ...]`
- **`truncated`** = `bool`

## class `ModelResult`

Decorators: `dataclass`

- **`update`** = `IncrementalUpdate`
- **`input_tokens`** = `int`
- **`output_tokens`** = `int`
- **`latency_seconds`** = `float`
- **`model_calls`** = `int`

## class `ModelCallFailed(RuntimeError)`

### `__init__(self, outcome: str, latency_seconds: float, *, input_tokens: int = 0, output_tokens: int = 0, model_calls: int = 1)`

## Functions

### `validate_moment_output(update: IncrementalUpdate, transcript: str) -> tuple[str, ...]`

Reject bullets that are mostly transcript text, and transcript speaker labels.

Short quotations and concise summaries can reuse transcript phrases. Only
bullets with at least ten words and an 80% ordered word overlap are treated
as transcript copies. Labels in transcript input are stripped before matching.

### `render_moment(segments: Sequence[Mapping[str, Any]], *, uid: str | None = None, conversation_id: str | None = None, owner_name: str | None = None, voice_order: Sequence[str] | None = None) -> MomentText`

Speaker-labelled lines, consecutive lines from one voice joined, head and tail kept.

### `build_messages(state_json: str, moment: str, *, now: datetime, tz_name: str, output_language: str | None = None, repair_instruction: str | None = None) -> list[tuple[str, str]]`

Fixed prefix first; the clock, state and new speech last.

### `invoke_model(uid: str, messages: list[tuple[str, str]]) -> Any`

### `run_incremental_update(uid: str, state_json: str, moment: str, *, known_item_ids: Sequence[str], now: datetime, tz_name: str, invoke = None, output_language: str | None = None, conversation_language: str | None = None, repair_instruction: str | None = None) -> ModelResult`

One cheap call. Raises ``ModelCallFailed`` (llm_error | parse_error); never partial state.

### `boundary_state(episode: Mapping[str, Any], moment: str, *, gap_seconds: float, source_changed: bool, episode_source: Optional[str], moment_source: Optional[str], speakers_changed: bool) -> str`

### `ask_same_occasion(state: str, *, ask = None) -> Optional[float]`

P(the new speech continues the episode), or None when Jev has no answer.

### `render_f_transcript(segments: Sequence[Mapping[str, Any]]) -> str`

Variant F rendering: time order, ``You`` for the owner, a name or voice label otherwise,
consecutive lines from one label merged. Matches the offline F run's ``render``.

### `f_boundary_state(previous: str, new: str) -> str`

Variant F state: the previous member's transcript tail and the new speech's head, nothing else.

### `ask_same_occasion_f(state: str, *, ask = None) -> Optional[float]`

Variant F: P(same occasion) on its own Jev lane, so its errors and timeouts are measured apart.

## Internal functions

### `_moment_prompt(output_language: str) -> str`

### `_quality_words(value: str) -> tuple[str, ...]`

### `_resolve_owner_name(uid: str | None) -> str | None`

### `_legacy_moment(segments: Sequence[Mapping[str, Any]], display: Any) -> tuple[str, int]`

### `_bounded_moment(rendered: str) -> str`

### `_usage(reply: Any) -> tuple[int, int]`

### `_invoke_and_parse(uid: str, messages: list[tuple[str, str]], invoke, known_item_ids: Sequence[str]) -> ModelResult`
