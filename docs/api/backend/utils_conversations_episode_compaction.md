# `utils.conversations.episode_compaction`

<small>`utils/conversations/episode_compaction.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/episode_compaction.py)</small>

Pure, bounded screen selection. Speech is never truncated or deduplicated.

**`_WORDS`** = `re.compile('[^\\W\\d_]{4,}', re.UNICODE)`

**`_CALL`** = `re.compile('\\b(joined|joining|waiting|participant|microphone|muted|call ended|left the call)\\b', re.I)`

**`_STOP`** = `{'this', 'that', 'with', 'from', 'have', 'will', 'what', 'your', 'they', 'there', 'about', 'would', 'could'}`

**`_SCREEN`** = `{'screen_frame', 'screen_ocr', 'message'}`


## Functions

### `episode_words(text: str) -> set[str]`

### `compact_episode_items(items: Sequence[Any]) -> list[Any]`

Prefer connected observations, preserving original IDs, times and attribution.

A lexical match ranks retrieval, never proves a connection. The model still
adjudicates it. Unknown/solo screens retain a small exploration allowance.
New lines in successive OCR observations survive; only repeated lines go.

### `compact_evidence_rows(items: Sequence[Any]) -> list[dict]`

Wire abbreviations only; durable evidence metadata stays unchanged.
