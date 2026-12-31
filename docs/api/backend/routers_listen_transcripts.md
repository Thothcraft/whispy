# `routers.listen.transcripts`

<small>`routers/listen/transcripts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/transcripts.py)</small>

Transcript, translation, and live-content persistence for listen sessions.

**`MAX_V2_PERSIST_ATTEMPTS`** = `5`

**`OVERSIZED_ROLLOVER_PROBE_SECONDS`** = `60.0`

**`LEGACY_PERSIST_SHRINK_FLOOR`** = `4`

**`LEGACY_PERSIST_STALL_REJECTS`** = `100`

**`LEGACY_VALUE_ERROR_ROLLOVER_FAILURES`** = `5`


## class `LateTranscriptReplyError(RuntimeError)`

Late speech committed, but its read-side reply could not be built.

## class `LegacyPhotoPersistError(RuntimeError)`

Speech committed; retry the photos without replaying that speech.

## class `ConversationCache`

Cache one live conversation without hiding its freshness contract.

### `__init__(self, loader: Any, monotonic: Any = time.monotonic, refresh_seconds: float = 30.0)`

### `async get(self, conversation_id: Optional[str], *, force_refresh: bool = False) -> Optional[Dict[str, Any]]`

### `update_segments(self, segments: List[Dict[str, Any]]) -> None`

### `clear(self) -> None`

## class `TranscriptProcessor`

### `__init__(self, host: Any)`

### `enqueue(self, segments: List[Dict[str, Any]]) -> None`

### `async flush_speaker_assignments(self, conversation_id: Optional[str], *, _retry: int = 0) -> None`

### `async on_translation_demand_changed(self) -> None`

### `async process_loop(self) -> None`

### `async flush_translations(self) -> None`

### `clear(self) -> None`

**Internal methods**

### `_queue_v2_retry(self, segments: List[Dict[str, Any]]) -> None`

Retry uncommitted text, then retain it for unplaced v1 persistence.

### `_queue_v2_fallback(self, raw: Dict[str, Any], *, reason: str = 'capacity_full') -> None`

Move overflow to the bounded, unplaced legacy persistence lane.

### `async _persist_v1_unplaced(self, raw: Dict[str, Any]) -> None`

Use the legacy segment transaction, keeping the SEND owner and ID.

### `_queue_v2_photos(self, photos: List[ConversationPhoto]) -> None`

### `async _load_conversation(self, conversation_id: str) -> Optional[Dict[str, Any]]`

### `async _on_translation_ready(self, segment_id: str, translated_text: str, _detected_language: str, conversation_id: str) -> bool`

### `async _update_live_conversation(self, conversation: Conversation, segments: List[TranscriptSegment], photos: List[ConversationPhoto], finished_at: datetime, started_at: Optional[datetime], audio_timeline: Optional[Dict[str, Any]] = None, update_finished_at: bool = True) -> Optional[tuple[Conversation, List[TranscriptSegment], List[str]]]`

### `_apply_speaker_identity_statuses(self, segments: List[TranscriptSegment]) -> None`

### `async _translate(self, segments: List[TranscriptSegment], conversation_id: str, removed: List[str]) -> None`

### `async _deliver_segments(self, client_segments: List[Dict[str, Any]]) -> bool`

Push live segments to the client without letting a gone client kill the loop.

A disconnect is normal, and the ASGI server answers a send after close with a
RuntimeError. Either way the socket is finished, not this loop: `process_loop`
still owes the session its final speaker-assignment flush.

### `async _deliver_live_updates(self, conversation: Conversation, updated: List[TranscriptSegment], removed: List[str], new_segments: List[TranscriptSegment], conversation_id: str) -> None`

Deliver one batch's live updates: client WS, pusher/realtime, onboarding, translation.

Shared by the legacy loop and the v2 batch path so the two persistence
modes never drift in what a delivered segment triggers downstream.

### `_handle_oversized_legacy_persist(self, error: Exception) -> bool`

True when a legacy persist failed with a permanent Firestore rejection.

A conversation at Firestore's 1 MiB ceiling refuses every content write,
and the same permanence holds for permission-denied or policy-refused
rows: re-persisting the same retained batch can never succeed, so the
loop would burn one rejected transaction per backoff tick while
``segment_buffer``'s maxlen silently evicted the oldest retained
speech. The caller reacts by retrying the drain without its newest tail
(oldest speech keeps its place and persists first on the smaller row)
and, once the batch is at the shrink floor, by probing the mid-session
rollover — the same recovery the no-merge-result path already
exercises — so retained and fresh speech land on a conversation
Firestore still accepts. Transient failures return False and keep
today's whole-batch retry.

### `_requeue_legacy_persist(self, segments, photos) -> None`

Retain a failed legacy drain for the next tick (buffers are bounded deques).

### `_stt_drain_pending(self) -> bool`

### `_reroute_unplaced(self, segments: List[Dict[str, Any]], *, base: float = 0.0) -> None`

Retain text with its SEND owner without claiming audio.

### `async _process_v2_batches(self, raw_segments: List[Dict[str, Any]], photos: List[ConversationPhoto], diarized_by_conversation: Dict[str, set[int]]) -> None`

Audio-timeline v2 persistence for one drain of the segment buffer.

Epoch-translated segments carry absolute projected wall start/end plus
the owning conversation resolved from their capture span. The current
generation gets the full live path (persist, deliver, translate,
speaker detection) with offsets projected against the conversation's
pinned first-audio origin; a late batch stays with its SEND owner.
Terminal owners receive unplaced text without reopening the row or
changing its finished time.

Late-but-open owners are **persist-only**: their segments are written
and speaker-detected on the row that owns them, but WebSocket
delivery, realtime integrations, onboarding and translation run for
the session's current conversation only — a client watching this
socket is watching the current conversation, and the late row's own
finalization owns its post-processing.

Only a conversation admitted as v2 from its first audio (a pinnable
origin, or an already-pinned marker) may carry the v2 marker. A
resumed row adopts its persisted ``started_at`` as the projection
base and stays legacy for its lifetime — no marker, no origin move.

### `async _write_fresh(self, segments: List[TranscriptSegment], photos: List[ConversationPhoto], finished_at: datetime, started_at: Optional[datetime], audio_timeline: Optional[Dict[str, Any]] = None) -> Optional[tuple[Conversation, List[TranscriptSegment], List[str]]]`

### `async _speaker_detection(self, segments: List[TranscriptSegment], abs_base: float, capture_windows: Optional[Dict[str, Tuple[float, float]]] = None, queue_from_raw: Optional[List[Dict[str, Any]]] = None) -> None`

Queue speaker embedding work at absolute wall seconds.

abs_base is the wall second of offset 0 for these segments: for v1 it
is first_audio_byte_timestamp - offset (== started_at), for v2 the
pinned conversation origin. Speaker clips cut from the ring buffer use
the same projection as the stored offsets.

capture_windows override that projection per segment id: when the
receiver located the segment's audio on the capture clock (every
server-STT session, flag or not), the clip window is that position,
which stays correct across provider failovers whose timestamps restart
at zero — the legacy first-audio + provider-time formula does not.

queue_from_raw queues embedding work from the provider's raw segments
instead of the post-merge ``segments``: the live merge re-labels a
merged turn with the absorbing id, whose window is not in this batch's
id-keyed map, while each raw segment keeps its own capture window (the
matcher's covered-audio subtraction dedupes overlapping re-sends).

### `_queue_raw_detections(self, raw_segments: List[Dict[str, Any]], capture_windows: Optional[Dict[str, Tuple[float, float]]], abs_base: float) -> None`

## Internal functions

### `_legacy_persist_reason(error: Exception) -> str`

### `_observe_refusal(speaker, reason, scope = None)`

### `_observe_embedding_admission(speaker, raw, enabled)`
