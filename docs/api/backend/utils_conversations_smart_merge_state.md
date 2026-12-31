# `utils.conversations.smart_merge_state`

<small>`utils/conversations/smart_merge_state.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/smart_merge_state.py)</small>

The Jev question and state for folding a conversation into its predecessor.

This is the benchmark's selected configuration: question wording A ("same
real-world occasion", a ``noul`` question) and input variant iv (chain-aware:
clock times and gap, up to four earlier conversations of the same stretch, A's
summary and transcript tail, B's summary and transcript head). Each input
raised dev AUC in the benchmark (0.707 -> 0.768 -> 0.820 -> 0.873), and the
threshold in ``config/conversation_smart_merge.py`` was measured on exactly
this text. Changing any sentence, section order, cap or rendering changes
calibration: bump ``QUESTION_VERSION`` and re-measure together.

A is always one *fragment*: the conversation as it was when it finished, with
its own title and summary. A survivor that already absorbed fragments keeps
their original titles and summaries in its ledger, so later decisions see the
same state shape the benchmark scored; they never read the survivor's
regenerated summary (the benchmark did not test one).

Durations and the gap are the stored wall fields (``finished_at - started_at``
and ``B.started_at - A.finished_at``), deliberately, because the benchmark
measured them that way. They are model input only, never a user-visible or
policy duration (``duration.py`` owns that).

Pure module: no I/O. Only the caller sees plaintext; records keep a hash.

**`QUESTION_NAME`** = `'decision'`

**`DEVICE_DESCRIPTIONS`** = `{'omi': 'the Omi pendant (a wearable microphone)', 'desktop': 'the Omi desktop app (microphone and system audio)', 'phon`

**`HEADER`** = `'Omi is a personal recorder that splits what it hears into conversations: a conversation ends after about two minutes wi`

**`STRETCH_HEADER`** = `'Earlier conversations in the same stretch, oldest first (each began within 30 minutes of the previous one ending; A con`


## class `Fragment`

One conversation as it finished: identity, wall times, and its own summary.

Decorators: `dataclass(frozen=True)`

- **`id`** = `str`
- **`started_at`** = `datetime`
- **`finished_at`** = `datetime`
- **`title`** = `str`
- **`overview`** = `str`

### `as_ledger_entry(self) -> dict[str, Any]`

### `from_ledger_entry(cls, entry: Mapping[str, Any]) -> Optional['Fragment']`

`@classmethod`

## Functions

### `transcript_lines(segments: Sequence[Mapping[str, Any]]) -> list[str]`

### `transcript_tail(segments: Sequence[Mapping[str, Any]], limit: int = TRANSCRIPT_EXCERPT_CHARS) -> str`

Whole lines from the end; one oversized line is cut from its start.

### `transcript_head(segments: Sequence[Mapping[str, Any]], limit: int = TRANSCRIPT_EXCERPT_CHARS) -> str`

Whole lines from the start; one oversized line is cut at its end.

### `build_state(*, source: str, a: Fragment, a_segments: Sequence[Mapping[str, Any]], b: Fragment, b_segments: Sequence[Mapping[str, Any]], stretch: Sequence[Fragment], tz: tzinfo) -> str`

Render benchmark variant iv. ``stretch`` is oldest first and already capped.

### `state_sha256(state: str) -> str`

Stored instead of the state: lets a reviewer match a record to a replay without any text.

## Internal functions

### `_clock(value: datetime, tz: tzinfo) -> str`

### `_minutes(seconds: float) -> int`

### `_summary_block(label: str, fragment: Fragment) -> str`
