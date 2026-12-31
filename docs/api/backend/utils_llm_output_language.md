# `utils.llm.output_language`

<small>`utils/llm/output_language.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/output_language.py)</small>

One output-language preference for every artifact derived from a conversation.

**`NON_LANGUAGE_CODES`** = `frozenset({'multi', 'auto', 'unknown', 'none', 'und'})`

**`_SAFE_LANGUAGE_TAG`** = `re.compile('[a-z]{2,3}(?:-(?:[a-z]{4}|[a-z]{2}|[0-9]{3}))?')`

**`_MIN_STATE_DETECT_CHARS`** = `20`

**`_SEGMENT_LANGUAGE_FIELDS`** = `('language', 'language_code', 'language_tag', 'detected_language', '_provider_language')`


## Functions

### `normalize_language(value: str | None) -> str`

Return a supported BCP-47 language token, or ``''`` for unsafe/unknown values.

### `language_preference(uid: str) -> str`

The user's explicit preference, normalized; '' when unset, unreadable or a sentinel.

### `capture_output_language(conversation_language: str | None, segments = None, *, preference: str = '') -> str`

Explicit preference; otherwise a non-English capture needs transcript agreement.

### `resolve_output_language(uid: str, conversation_language: str | None, segments = None) -> str`

### `languages_match(left: Optional[str], right: Optional[str]) -> bool`

Compare safe language tags at the base-language precision of local detection.

### `dominant_segment_language(segments: Any) -> str`

Choose the character-weighted dominant language from an in-memory segment batch.

Prefer an existing per-segment language tag. When the stream did not retain one,
detect only sufficiently long segments locally; no provider call or database read
is made. Short/noisy text is deliberately left unknown.
