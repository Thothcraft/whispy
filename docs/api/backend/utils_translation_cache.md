# `utils.translation_cache`

<small>`utils/translation_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation_cache.py)</small>

## class `TranscriptSegmentLanguageCache`

Tracks per-segment language detection state using free local detection only.
Once a segment is detected as non-target-language, it stays that way
(the segment will be translated).

### `__init__(self)`

### `is_in_target_language(self, segment_id: str, text: str, target_language: str) -> bool`

### `update_from_translate_response(self, segment_id: str, detected_lang: str, target_language: str)`

Update cache using detected_language_code from translate API response (free).
target_language should be base-normalized (e.g. "en" not "en-US").

### `delete_cache(self, segment_id: str) -> None`

## class `ConversationLanguageState`

Conversation-level + speaker-level language state for the monolingual gate.

Replaces per-segment detection with conversation-wide tracking:
- After MONOLINGUAL_THRESHOLD consecutive confident target-language detections,
  enter monolingual mode (skip translation entirely).
- Exit immediately on any confident foreign-language detection.
- Periodic probes in monolingual mode to detect code-switching.

- **`MONOLINGUAL_THRESHOLD`** = `4`
- **`PROBE_INTERVAL_SECONDS`** = `30.0`

### `__init__(self, target_language: str)`

### `observe(self, text: str, speaker_id: Optional[int] = None) -> bool`

Observe a segment and return True if translation should be skipped.

Returns True = skip translation (monolingual gate active).
Returns False = translation may be needed.

### `observe_detection(self, detected_lang: Optional[str], confidence: float, speaker_id: Optional[int] = None) -> bool`

Apply an already-computed local or provider language detection.

### `source_is_plausible(self, text: str, expected_languages: tuple[str, ...]) -> bool`

A short fragment cannot teach its own prior or poison shared caches.

Expected languages are spoken-language hints, not reading preferences.
A substantial confident sample admits an unlisted language immediately.
Without a profile, require substantial Latin-script evidence or a clear
non-Latin script. Short ambiguous Latin fragments defer until a longer
sample establishes their language in this conversation.

### `should_probe(self) -> bool`

In monolingual mode, periodically allow a detection check.

### `is_speaker_foreign(self, speaker_id: int) -> bool`

Check if a specific speaker was last detected as foreign.

## Functions

### `should_persist_translation(source_text: str, translated_text: str, detected_lang: Optional[str], target_language: Optional[str]) -> bool`

Persist only when translation materially changes text.

This prevents no-op "translations" (for example English->English) from
creating a translation badge in the UI.

## Internal functions

### `_normalize_base_language(language: Optional[str]) -> Optional[str]`
