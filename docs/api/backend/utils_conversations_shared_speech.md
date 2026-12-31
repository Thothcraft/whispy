# `utils.conversations.shared_speech`

<small>`utils/conversations/shared_speech.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/shared_speech.py)</small>

Content evidence that two captures heard the same speech (#3244).

Wall-clock overlap only proposes a pair: on production dual-surface accounts
most window-overlapping pairs carry little shared text, and live timelines can
sit minutes apart. Grouping therefore requires the captures to share word
trigrams. Containment is measured against the smaller transcript, so a capture
that also heard speech the other did not (the pendant in the room, the laptop's
remote participants) still confirms on the part both heard.

Thresholds come from the 2026-09-23 baseline (omi-knowledge-base project
`cross-surface-continuity`): unrelated same-user cross-surface pairs reached a
trigram containment p99 of 0.13, while same-speech pairs clustered at 0.2-0.8.

**`MIN_WORDS`** = `30`

**`MIN_SHARED_TRIGRAMS`** = `15`

**`MIN_CONTAINMENT`** = `0.25`

**`_WORD`** = `re.compile("[^\\W_]+(?:'[^\\W_]+)?", re.UNICODE)`


## class `SharedSpeech`

Decorators: `dataclass(frozen=True)`

- **`containment`** = `float`
- **`shared_trigrams`** = `int`
- **`min_words`** = `int`

### `confirms(self) -> bool`

### `evidence(self) -> dict`

Numeric-only record; never carries transcript text.

## Functions

### `transcript_words(segments: Iterable[Any] | None) -> list[str]`

### `measure_shared_speech(first: Iterable[Any] | None, second: Iterable[Any] | None) -> SharedSpeech`

## Internal functions

### `_threshold(name: str, default: float, maximum: float = math.inf) -> float`

### `_segment_text(segment: Any) -> str`

### `_trigrams(words: list[str]) -> set[tuple[str, str, str]]`
