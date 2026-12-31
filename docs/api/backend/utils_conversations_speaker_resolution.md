# `utils.conversations.speaker_resolution`

<small>`utils/conversations/speaker_resolution.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/speaker_resolution.py)</small>

Resolve stored conversation audio before processing reads speaker identity.
Capture IDs restart across providers and uploads; the pure resolver unifies them.
Encrypted embeddings bound repeat work; missing audio abstains and manual receipts govern projections.

**`EMBED_TIMEOUT_SECONDS`** = `10.0`

**`MAX_CONSECUTIVE_EMBED_FAILURES`** = `3`

**`CACHE_FORMAT_VERSION`** = `1`

**`MATCH_SOURCE`** = `'conversation_voice'`

**`MIN_RESOLVED_COVERAGE`** = `0.9`

**`CAPTURE_SPAN_KEY_PREFIX`** = `'capture-span:'`

**`MAX_ADVISORY_PLACEMENTS`** = `1500`

**`MAX_PLACEMENT_SPANS`** = `10000`

**`PER_WINDOW_MAX_DOWNLOADS`** = `600`

**`PER_WINDOW_EMBED_RESERVE_SECONDS`** = `0.25`

**`PER_WINDOW_MAX_PCM_BYTES`** = `128 * 1024 * 1024`

**`_IDENTITY_FIELDS`** = `('id', 'speaker_id', 'speaker_id_scope', 'is_user', 'person_id', 'speaker_identity_status', 'speaker_match_source', 'spe`

**`NO_EMBEDDINGS_REASONS`** = `frozenset({'all_short', 'no_eligible', 'chunk_boundary', 'clip_too_short', 'embed_failed', 'budget', 'max_embeddings', '`


## class `EmbeddingDiagnostics`

Decorators: `dataclass`

- **`clip_skips`** = `int`
- **`clip_too_short`** = `int`
- **`chunk_boundary`** = `int`
- **`embed_failures`** = `int`
- **`clips`** = `int`
- **`attempted`** = `int`

## Functions

### `resolver_reason(reason: str) -> None`

### `resolution_enabled() -> bool`

### `encode_cache(entries: CacheEntries, evidence_seconds: Optional[Mapping[str, float]] = None, enrollment_bindings: Optional[Mapping] = None) -> bytes`

### `decode_cache(data: Optional[bytes], evidence_seconds: Optional[Dict[str, float]] = None) -> CacheEntries`

### `load_voiceprints_for_resolution(uid: str, *, allow_audio_repair: bool = True, require_complete: bool = False) -> Dict[str, np.ndarray]`

### `apply_speaker_resolution(conversation: Conversation, speaker_ids: Mapping[str, int], identities: Mapping[int, Identity], identity_statuses: Mapping[int, str], *, owner_voiceprint_available: bool, contradicted_segment_ids: Optional[set[str]] = None, scope: Optional[str] = None) -> None`

### `resolve_speakers_for_processing(uid: str, conversation: Any, *, budget_seconds: Optional[float] = None, max_embedding_attempts: Optional[int] = None, allow_owner_audio_repair: bool = True, final_pass_runner = None, skip_automatic: bool = False) -> bool`

`@owner_diagnostics.observe_resolver`

Resolve voices and return whether the manual receipt was read and applied.

### `completed_identity_retry_skip_reason(raw: Optional[Mapping[str, Any]]) -> Optional[str]`

### `completed_identity_retry_eligible(raw: Optional[Mapping[str, Any]]) -> bool`

### `refresh_completed_speaker_identity(uid: str, conversation_id: str, *, candidate: Optional[dict] = None) -> bool`

Identity-only retry: advisory 5s budget, 24 model attempts, no profile repair.

Desktop/channel admission stays unchanged. The selected snapshot retains
its row CAS, so a concurrent manual write or deletion vetoes publication.

## Internal functions

### `_budget_seconds() -> float`

### `_max_new_embeddings() -> int`

### `_duration(segment: TranscriptSegment) -> float`

### `_embed_missing(uid: str, conversation: Conversation, pending: List[TranscriptSegment], cache: CacheEntries, deadline: float, *, placements: Optional[Mapping[str, AudioPlacement]] = None, keys: Optional[Mapping[str, str]] = None, session: Optional[AudioChunkReadSession] = None, diagnostics: Optional[EmbeddingDiagnostics] = None, evidence_seconds: Optional[Dict[str, float]] = None, measured_windows: Optional[Dict[str, Tuple[float, float]]] = None, max_attempts: Optional[int] = None) -> Tuple[int, str]`

Embed ``pending`` segments from stored audio into ``cache``; returns (count, stop reason).

### `_verified_read_session(uid: str, conversation: Conversation, audio_files: Any, pending: List[TranscriptSegment], placements: Mapping[str, AudioPlacement], deadline: float) -> Optional[AudioChunkReadSession]`

Prove each window from generation-pinned PCM within one shared I/O budget.

Validate the inventory once, then decode only objects that could intersect
the requested windows. A failed window abstains; previously proven windows
remain usable when another window is missing, ambiguous or over budget.

### `_capture_trusted(segments: List[TranscriptSegment]) -> bool`

One capture scope means one diarization, so its ids already name voices.

### `_without_resolution(conversation: Conversation, outcome: str, *, reason: str = 'none', force_unavailable: bool = False, diagnostics: Optional[Mapping[str, Any]] = None) -> None`

### `_apply_receipt_overlay(conversation: Conversation, receipt: Mapping[str, Any]) -> bool`

Replay the receipt onto the in-memory transcript; returns whether it bit.

### `_resolution_reason(placement_reasons: List[str]) -> str`

One bounded reason for a resolved/partial outcome from the placements used.

### `_no_embeddings_diagnostics(segments: List[TranscriptSegment], vectors: Mapping[str, np.ndarray], pending: List[TranscriptSegment], new_embeddings: int, stop: str, diagnostics: EmbeddingDiagnostics, stale: List[str]) -> Tuple[str, Dict[str, Any]]`

### `_inventory_refusal_reason(index, placements, segments, invalid_text = ()) -> str`

Classify an already taken global veto; no new placement/read/proof work.

### `_resolve(uid: str, conversation: Conversation, *, receipt: Mapping[str, Any], deadline: float, max_embedding_attempts: Optional[int] = None, allow_owner_audio_repair: bool = True) -> None`

### `_resolve_original_batch(uid, conversation, *, receipt, deadline, max_embedding_attempts, allow_owner_audio_repair)`
