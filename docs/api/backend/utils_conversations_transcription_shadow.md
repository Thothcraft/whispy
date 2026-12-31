# `utils.conversations.transcription_shadow`

<small>`utils/conversations/transcription_shadow.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/transcription_shadow.py)</small>

Opt-in, bounded final-pass comparison and separately gated record promotion.

The default shadow path never mutates the record. A tracked background task
waits for upload flush, then a bounded pool performs storage, transcription and
comparison. Authoritative mode requires a safe remap and current record revision.
A restart can lose a sample; finalization admission remains independent.

**`_OUTCOMES`** = `{'ok', 'failed', 'timeout', 'partial_audio', 'no_audio', 'skipped_budget'}`

**`_PCM_BYTES_PER_SECOND`** = `32000`

**`_SILENCE_FRAME_BYTES`** = `3200`

**`_SILENCE_BREAK_FRAMES`** = `10`

**`_WINDOW_MARGIN_BYTES`** = `3 * _SILENCE_FRAME_BYTES`

**`_MAX_WINDOW_BYTES`** = `90 * _PCM_BYTES_PER_SECOND`

**`_FORCED_CONTEXT_BYTES`** = `10 * _PCM_BYTES_PER_SECOND`

**`SHADOW_OUTCOMES`** = `Counter('omi_transcription_shadow_total', 'Bounded final-pass shadow outcomes', ['outcome'])`

**`SHADOW_LATENCY`** = `Histogram('omi_transcription_shadow_latency_seconds', 'Final-pass shadow duration')`

**`SHADOW_WORD_DISTANCE`** = `Histogram('omi_transcription_shadow_word_distance', 'Word edit distance versus streaming transcript', ['outcome'], bucke`

**`SHADOW_OWNER_DELTA`** = `Histogram('omi_transcription_shadow_owner_delta_ratio', 'Owner-attributed seconds absolute delta divided by maximum owne`

**`SHADOW_REMAP_SUCCESS`** = `Histogram('omi_transcription_shadow_remap_success_rate', 'Fraction of live segments mapped to the shadow pass', ['outcom`

**`SHADOW_REMAP_SAFE`** = `Counter('omi_transcription_shadow_remap_safe_total', 'Shadow remap safety verdicts', ['outcome', 'safe'])`

**`_RESERVE_SCRIPT`** = `"\nif redis.call('exists', KEYS[2]) == 1 then return 2 end\nlocal spent = tonumber(redis.call('get', KEYS[1]) or '0')\ni`


## class `_BudgetExceeded(RuntimeError)` *(internal)*

## Functions

### `maybe_start_shadow(uid: str, conversation: Conversation) -> None`

Called after lease admission and before canonical processing; never raises.

## Internal functions

### `_shadow_parakeet(speech_pcm: bytes) -> Any`

### `_enabled(uid: str, conversation: Conversation) -> bool`

### `async _run_later(uid: str, conversation_id: str) -> None`

### `_reserve_budget(conversation_id: str, seconds: float) -> str`

### `_words(text: str) -> list[str]`

### `_word_distance(a: list[str], b: list[str]) -> float | None`

### `_source_refs(value: Any) -> list[list[str]]`

### `_epoch(moment: Any) -> float | None`

### `_audio_windows(pcm: bytes) -> list[tuple[int, int, int]]`

Return (start, end, owned_start) byte ranges on the original PCM clock.

A stored upload batch can contain a few seconds of speech followed by tens
of seconds of delivered digital silence. Posting that whole batch invites
TDT to repeat the speech into silence. Silence breaks also give each new
request an utterance onset. Forced cuts retain ten seconds of context; only
words extending beyond the previously owned audio are accepted.

Only *digital* silence is skipped. A low-level recording is never classified
as silence by an amplitude threshold.

### `_make_pass(uid: str, conversation: Conversation, *, deadline: float, reserved_seconds: float, final_result: dict[str, Any] | None = None) -> tuple[list[TranscriptSegment], dict[str, float]]`

### `_compare(conversation: Conversation, passed: list[TranscriptSegment], audio: dict[str, float], receipt: dict) -> dict`

### `_record_comparison_metrics(result: dict[str, Any], outcome: str) -> None`

Aggregate only bounded scalar comparison measures; no identity labels.

### `_legacy_final_pass_allowed(uid: str) -> bool`

Blocking (the pass runs on its own executor): new legacy final-pass work only at ``on``.

### `_claim_shadow_owner(uid: str, conversation_id: str, raw: dict, *, policy = None) -> dict | None`

### `_run_shadow(uid: str, conversation_id: str) -> None`

### `_store_result(uid: str, conversation_id: str, result: dict[str, Any], *, version: str = 'v1') -> None`
