# `utils.conversations.overlap_shared_speech`

<small>`utils/conversations/overlap_shared_speech.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/overlap_shared_speech.py)</small>

Bounded, deterministic evidence of sentences heard in the same overlap.

No speaker identity, provider, LLM, persistence or configurable scoring cutoffs.
Unknown timing cannot add evidence; work overflow abstains. See docs/operational/capture-shared-speech.md.

**`VERSION`** = `'overlap_shared_speech_v1'`

**`SKEW_SECONDS`** = `15.0`

**`MIN_WORDS`** = `30`

**`MIN_WINDOW_JACCARD`** = `0.25`

**`MIN_LINE_JACCARD`** = `0.5`

**`MIN_SHARED_WORDS`** = `20`

**`MIN_SHARED_BIGRAMS`** = `8`

**`MIN_SUPPORT_SECONDS`** = `10.0`

**`MIN_MATCHED_SPEECH_SECONDS`** = `15.0`

**`MIN_LINE_SECONDS`** = `1.0`

**`ROUNDING_SECONDS`** = `1e-06`

**`MAX_WORDS`** = `64000`

**`MAX_SEGMENT_SECONDS`** = `90.0`

**`MAX_COMPARISONS`** = `16384`

**`MAX_TOKEN_WORK`** = `524288`

**`MAX_LCS_CELLS`** = `262144`

**`_WORD`** = `re.compile('[^\\W_]+', re.UNICODE)`


## class `OverlapSharedSpeech`

Decorators: `dataclass(frozen=True)`

- **`would_join`** = `bool`
- **`reason`** = `str`
- **`window_jaccard`** = `float`
- **`matched_sentences`** = `int`
- **`shared_words`** = `int`
- **`shared_bigrams`** = `int`
- **`support_seconds`** = `float`
- **`min_words`** = `int`
- **`matched_speech_seconds`** = `float`
- **`dropped_segments`** = `int`
- **`unknown_words`** = `int`

### `evidence(self) -> dict`

## class `_Rejected(Exception)` *(internal)*

## Functions

### `field(row: Any, name: str) -> Any`

### `pair_category(first: Any, second: Any) -> str`

### `shared_speech_group_guard(rows: Mapping[str, Any], _transaction: Any, _client: Any) -> bool`

Recheck every member's current eligibility without decrypting in the transaction.

### `measure_overlap_shared_speech(first: Any, second: Any) -> OverlapSharedSpeech`

Require both overlap speech and two independent, time-aligned sentences.

One-to-one line assignment prevents one line/duplicate diarization from
supplying multiple confirmations. Repetition cannot inflate distinct support.

## Internal functions

### `_epoch(value: Any) -> float`

### `_number(value: Any) -> bool`

### `_window(row: Any) -> tuple[float, float]`

### `_lines(row: Any, window: tuple[float, float], lo: float, hi: float) -> tuple[list, int, int]`

### `_ordered_words(a: tuple[str, ...], b: tuple[str, ...]) -> list[str]`

LCS alignment; the caller budgets its exact cell work before calling.

### `_speech_seconds(lines: list, indices: set[int]) -> float`
