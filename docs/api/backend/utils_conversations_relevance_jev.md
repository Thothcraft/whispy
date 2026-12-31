# `utils.conversations.relevance_jev`

<small>`utils/conversations/relevance_jev.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/relevance_jev.py)</small>

The Jev question for the relevance model tier (``relevance.py``, #14835).

Wording B from the 2026-09-23 benchmark ("would the user want to find this
later"), asked about the transcript in the shipped ``User:`` / ``Speaker N:``
format plus its word count. The state deliberately omits the conversation
duration and the ``conv_discard`` "under 2 minutes, apply a higher bar"
clause: measured durations are unreliable (most short captures read as under
120 s, often 0 s), and that clause is what made gpt-5-nano discard real
conversations in the benchmark.

Only the question text and state shape live here; the threshold and the tier
order live in ``relevance.py``. Changing the wording changes calibration, so
bump ``QUESTION_VERSION`` and re-measure the threshold together.

**`LANE`** = `'conversation_relevance'`

**`QUESTION_VERSION`** = `'relevance_b1'`

**`QUESTION_NAME`** = `'worth_keeping'`


## Functions

### `relevance_transcript(segments: Sequence[TranscriptSegment]) -> str`

The shipped transcript rendering, without names from the people map.

### `relevance_state(transcript: str) -> str`

### `jev_tier_applies(transcript: str) -> bool`

Jev replaces ``conv_discard`` only where the benchmark measured it.

An empty transcript and anything over ``KEEP_WORD_COUNT`` stay on the
existing path (``conv_discard`` keeps long transcripts without a model
call). Photos and trusted wake-word markers are excluded by the caller.

### `jev_discard_probability(transcript: str, *, record_outcome: bool = False) -> Optional[float]`

P(discard) = 1 - P(worth keeping), or ``None`` when Jev gave no answer.

## Internal functions

### `_observe_primary_outcome(outcome: str) -> None`
