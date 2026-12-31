# `utils.translation_coordinator`

<small>`utils/translation_coordinator.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation_coordinator.py)</small>

TranslationCoordinator — orchestrates cost-effective real-time translation.

Replaces the scattered state in transcribe.py with a single coordinator that:
- Tracks per-segment committed text (prefix-safe)
- Gates translation on text stability signals
- Batches eligible segments into minimal provider API calls
- Integrates with ConversationLanguageState for monolingual gating
- Supports negative caching to avoid re-checking known target-language text

Issue #6155.

**`STABILITY_PUNCTUATION`** = `'punctuation'`

**`STABILITY_SPEAKER_SWITCH`** = `'speaker_switch'`

**`STABILITY_SILENCE_GAP`** = `'silence_gap'`

**`STABILITY_IS_FINAL`** = `'is_final'`

**`STABILITY_SOFT_BOUNDARY`** = `'soft_boundary'`

**`SOFT_BOUNDARY_TOKEN_COUNT`** = `12`

**`SOFT_BOUNDARY_OPEN_SECONDS`** = `3.0`

**`BATCH_WINDOW_SECONDS`** = `0.25`


## class `SegmentState`

Per-segment tracking state for the coordinator.

Decorators: `dataclass`

- **`segment_id`** = `str`
- **`committed_text`** = `str`
- **`latest_text`** = `str`
- **`last_update_at`** = `float`
- **`assembled_translation`** = `Optional[str]`
- **`detected_lang`** = `Optional[str]`
- **`version`** = `int`

## class `TranslationCoordinator`

Orchestrates real-time translation for a single WebSocket session.

## Architecture

This coordinator implements SINGLE-PHASE translation: every stable text
update is sent in full to the configured translation provider with the
complete segment text. See DD-008 design doc
(`deep-dives/DD-008-design-review.md`) for the planned TWO-PHASE
architecture (streaming deltas + final full-sentence translation).

## Data Flow

observe() → [stability gates] → batch_buffer → _flush_batch()
    → translate_outcomes() → [LRU → Redis → provider chain]
    → on_translation_ready() → Firestore persist + WebSocket push

## Cost Note

Because we send full text (not delta), each evolving segment generates
multiple overlapping translations, so cost scales with redundant chars.
Translation runs on Luna (feature 'translation', gpt-6-luna). The priced
source of truth is llm_gateway/config/cost_rate_cards.yaml card
openai.gpt-6-luna.2026-09-22: $0.10/M input and $0.60/M output tokens,
and the gateway ledger records actual spend. At ~4 chars/token the
translated text alone is ~$0.025/M chars in and ~$0.15/M chars out, before
prompt overhead. The old "$4,282/mo for 284M chars" figure was the Google
Translate V3 era and no longer applies.

## Key Trade-off

Translation quality (full context) vs cost (redundant chars).
Currently optimized for quality. See DD-008 for path to both.

### `__init__(self, target_language: str, translation_service: TranslationService, on_translation_ready: Callable[[str, str, str, str], Awaitable[bool | None]], language_state: Optional[ConversationLanguageState] = None, source_language: str = '', expected_languages: Tuple[str, ...] = (), realtime_interpreter: bool = False, uid: str = '', demand: TranslationDemand | None = None, spawn_task: Callable[..., asyncio.Task[None]] | None = None)`

### `result_context(self, segment_id: str, conversation_id: str) -> tuple[str, str, object | None] | None`

### `demand_changed(self) -> None`

### `async observe(self, updated_segments: List[TranscriptSegment], removed_ids: List[str], conversation_id: str) -> None`

Process updated segments and queue eligible ones for translation.

Args:
    updated_segments: Segments that were added or modified.
    removed_ids: Segment IDs that were removed (merged away).
    conversation_id: Current conversation ID.

### `async wait_inflight(self) -> None`

### `async flush(self)`

Flush all pending translations before session cleanup.

### `handle_segment_merge(self, merge_map: Dict[str, str])`

Update tracking when segments are merged.

merge_map: {removed_id -> surviving_id} — text from removed segments
was merged into the surviving segment.

**Internal methods**

### `_next_version(self) -> int`

### `_get_or_create_state(self, segment_id: str) -> SegmentState`

### `_admission(self) -> DemandPolicy`

### `_target_language_supported(self) -> bool`

Whether the active provider lane can serve this session's target.

The viewed policy is Luna-only and serves any target; every other lane
dispatches to the session service's primary provider, and an NLLB
primary rejects targets outside NLLB_SUPPORTED_TARGET_LANGUAGES with a
400 on every call.

### `async _observe_segment(self, segment: TranscriptSegment, conversation_id: str, now: float) -> None`

### `async _reconcile_changed_prefix(self, segment_id: str, text: str, state: SegmentState, conversation_id: str, now: float) -> bool`

Reconcile a non-prefix update, returning whether cached work handled it.

### `_adopt_cached_prefix(state: SegmentState, text: str, translated_text: str, detected_lang: str, now: float) -> None`

`@staticmethod`

### `async _commit_target_language_text(self, state: SegmentState, text: str, skip_metric: str) -> None`

Commit a local skip and persist its shared negative-cache decision.

### `_queue_translation(self, segment_id: str, text: str, conversation_id: str, state: SegmentState) -> None`

Queue full text for provider context; delta translation remains deferred by DD-008.

### `_invalidate_segment_work(self, segment_id: str, state: SegmentState) -> None`

### `_cancel_batch_timer(self) -> None`

### `_spawn(self, coro: Awaitable[None], name: str) -> asyncio.Task[None]`

### `_restart_batch_timer(self) -> None`

### `async _flush_after_batch_window(self) -> None`

### `async _flush_batch(self)`

Translate all queued segments in a single batched API call.

This method is shielded from cancellation to prevent losing in-flight results.

## Internal functions

### `_is_text_stable(text: str, signals: Set[str]) -> bool`

Check if text is considered stable enough for translation.

### `_compute_stability_signals(text: str, last_update_at: float, now: float, prev_speaker_id: Optional[int], curr_speaker_id: Optional[int]) -> Set[str]`

Compute stability signals from text content and timing.
