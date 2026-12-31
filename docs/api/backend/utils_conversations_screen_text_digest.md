# `utils.conversations.screen_text_digest`

<small>`utils/conversations/screen_text_digest.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/screen_text_digest.py)</small>

Condense screen-activity rows from a meeting window into prompt-sized evidence.

Pure: no I/O. Real OCR from a browser session is dominated by chrome that repeats
on every frame (the tab strip, bookmarks, "Ask Gemini"), so a naive first-N-chars
render spends the whole budget on text that identifies nothing. The useful signal
is usually the set of distinct windows (a LinkedIn profile opened from the invite,
a shared doc) plus the OCR fragments that are NOT repeated across frames.

**`MAX_TITLES`** = `20`

**`MAX_TITLE_CHARACTERS`** = `1000`

**`_FRAGMENT_SPLIT`** = `re.compile('\\s*(?:[•·|\\n]|\\s{2,}| - | — )\\s*')`

**`_TITLE_NOISE`** = `(re.compile('\\s*-\\s*High memory usage\\s*-\\s*[\\d.]+\\s*[KMG]B', re.IGNORECASE), re.compile('^\\(\\d+\\)\\s*'))`

**`_MIN_FRAGMENT`** = `3`

**`_MESSAGING_APPS`** = `frozenset({'telegram', 'slack', 'discord', 'whatsapp', 'messages', 'signal', 'wechat', 'messenger', 'line', 'mail'})`

**`MESSAGING_APPS`** = `_MESSAGING_APPS`

**`_CALL_TITLES`** = `('Google Meet call', 'Zoom call', 'Microsoft Teams call')`


## Functions

### `digest_screen_rows(rows: Iterable[Any], budget: int) -> str`

Return distinct window titles first, then OCR with frame-repeated chrome removed.

## Internal functions

### `_clean_title(title: Optional[str]) -> Optional[str]`

### `_fragments(ocr: str) -> list[str]`
