# `utils.translation_language`

<small>`utils/translation_language.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation_language.py)</small>

**`MAX_DETECTION_CACHE_SIZE`** = `1000`

**`LANGDETECT_RELIABLE_LANGUAGES`** = `{'af', 'ar', 'bg', 'bn', 'ca', 'cs', 'cy', 'da', 'de', 'el', 'en', 'es', 'et', 'fa', 'fi', 'fr', 'gu', 'he', 'hi', 'hr',`

**`NLLB_SUPPORTED_SOURCE_LANGUAGES`** = `{'en', 'es', 'zh', 'hi', 'pt', 'ru', 'ja', 'de', 'ar', 'fr', 'it', 'ko', 'nl', 'th', 'tr', 'uk', 'ur', 'vi'}`

**`NLLB_SUPPORTED_TARGET_LANGUAGES`** = `NLLB_SUPPORTED_SOURCE_LANGUAGES`

**`MIN_CONFIDENT_CHARS`** = `12`

**`CONFIDENCE_TARGET_SKIP`** = `0.9`

**`CONFIDENCE_FOREIGN_TRANSLATE`** = `0.8`


## class `TranslationNeed(str, Enum)`

Result of classify_translation_need().

- **`SKIP`** = `'skip'`
- **`TRANSLATE`** = `'translate'`
- **`DEFER`** = `'defer'`

## Functions

### `detect_language(text: str, remove_non_lexical: bool = False, hint_language: Optional[str] = None) -> Optional[str]`

Detect language using free local langdetect library only (no paid API calls).

### `detect_language_with_confidence(text: str, remove_non_lexical: bool = True, hint_language: Optional[str] = None) -> Tuple[Optional[str], float]`

Detect language with confidence score using langdetect.detect_langs().

Returns (language_code, confidence) where confidence is 0.0-1.0.
Returns (None, 0.0) if detection fails or text is too short.

### `classify_translation_need(text: str, target_language: str, is_stable: bool = False) -> TranslationNeed`

Classify whether text needs translation based on confidence-based detection.

Args:
    text: The segment text to classify.
    target_language: The user's target language (e.g., 'en').
    is_stable: Whether the text is considered stable (sentence-complete, etc.).

Returns:
    TranslationNeed.SKIP — confident target language, no translation needed.
    TranslationNeed.TRANSLATE — confident foreign language and stable text.
    TranslationNeed.DEFER — uncertain, wait for more text or closing signal.

### `expected_foreign_language(text: str, target: str, expected: Tuple[str, ...]) -> Optional[str]`

Look for confident expected foreign clauses hidden by a dominant language.

Bounded to eight clauses / 1024 characters. This does not infer languages
from the profile alone and never changes the STT provider's inputs.

### `split_into_sentences(text: str) -> List[str]`

Splits text into sentences based on sentence-ending punctuation and newlines.

Recognizes Unicode sentence enders for CJK, Arabic, Hindi, and other non-English languages.
Protects common abbreviations (Mr., Dr., U.S., 3.14, etc.) from being split
by temporarily replacing them with placeholders before splitting.

## Internal functions

### `_ensure_detector_seeded() -> None`

Apply deterministic langdetect configuration at the call boundary.

### `_detect_with_langdetect(text: str, hint_language: Optional[str] = None) -> Optional[str]`

### `_should_merge(prev: str, nxt: str) -> bool`

Decide whether to merge prev segment into the next one.

Returns True when prev ends with a sentence-ending punctuation mark but
appears to be a fragment rather than a complete sentence (e.g., an
abbreviation tail like 'U.S.' or a short title like 'Dr.').

This function is pure regex-based (no PySBD) and thread-safe.
