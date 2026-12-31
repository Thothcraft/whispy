# `models.transcript_segment`

<small>`models/transcript_segment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/transcript_segment.py)</small>

**`SENTENCE_ENDERS`** = `frozenset('.?!。！？؟۔।॥')`

**`SENTENCE_ENDERS_CLASS`** = `'[' + re.escape(''.join(SENTENCE_ENDERS)) + ']'`

**`SENTENCE_SPLIT_RE`** = `re.compile('(?<=' + SENTENCE_ENDERS_CLASS + ')\\s*')`

**`SENTENCE_FINDALL_RE`** = `re.compile('[^' + re.escape(''.join(SENTENCE_ENDERS)) + ']+(?:' + SENTENCE_ENDERS_CLASS + '\\s*|\\s*$)')`

**`CROSS_SPEAKER_REPAIR_MAX_GAP_SECONDS`** = `3`

**`AUDIO_SOURCE_MERGE_TOLERANCE_SECONDS`** = `0.001`

**`GROUPING_INTERNAL_FIELDS`** = `('provider_speaker', 'speaker_grouping_shadow', 'speaker_grouping_shadow_expires_at', 'speaker_grouping_internal')`


## class `CombineSegmentsResult`

3-tuple unpack for existing callers, plus an explicit absorbed-id map.

``list(removed_ids)`` (or JSON / executor copies) must not be how the remap
travels — pass ``absorbed_into`` as its own value.

Decorators: `dataclass(frozen=True)`

- **`segments`** = `List['TranscriptSegment']`
- **`joined`** = `List['TranscriptSegment']`
- **`removed_ids`** = `List[str]`
- **`absorbed_into`** = `Dict[str, str]`

### `__iter__(self)`

## class `Translation(BaseModel)`

- **`lang`** = `str`
- **`text`** = `str`

## class `SpeakerIdentityStatus(str, Enum)`

Evidence state behind the legacy boolean ``is_user`` projection.

- **`unknown`** = `'unknown'`
- **`user`** = `'user'`
- **`not_user`** = `'not_user'`
- **`no_match`** = `'no_match'`
- **`ambiguous`** = `'ambiguous'`

## class `TranscriptSegment(BaseModel)`

- **`id`** = `Optional[str]`
- **`text`** = `str`
- **`original_text`** = `Optional[str]`
- **`speaker`** = `Optional[str]`
- **`speaker_id`** = `Optional[int]`
- **`is_user`** = `bool`
- **`person_id`** = `Optional[str]`
- **`speaker_label_source`** = `Optional[Literal['manual', 'auto', 'carried']]`
- **`start`** = `float`
- **`end`** = `float`
- **`translations`** = `Optional[List[Translation]]`
- **`speech_profile_processed`** = `bool`
- **`stt_provider`** = `Optional[str]`
- **`speaker_word_seconds`** = `SkipJsonSchema[Optional[float]]`
- **`speaker_match_source`** = `SkipJsonSchema[Optional[str]]`
- **`speaker_id_scope`** = `Optional[str]`
- **`speaker_identity_status`** = `SkipJsonSchema[str]`
- **`audio_alignment`** = `SkipJsonSchema[Optional[str]]`
- **`audio_capture_run`** = `SkipJsonSchema[Optional[int]]`
- **`audio_capture_start`** = `SkipJsonSchema[Optional[float]]`
- **`audio_capture_end`** = `SkipJsonSchema[Optional[float]]`
- **`audio_source`** = `SkipJsonSchema[Optional[Dict[str, Any]]]`
- **`recurring_voice_id`** = `SkipJsonSchema[Optional[str]]`
- **`voice_candidates`** = `SkipJsonSchema[Optional[List[Dict[str, Any]]]]`
- **`speaker_match_scores`** = `SkipJsonSchema[Optional[Dict[str, Any]]]`
- **`provider_speaker`** = `SkipJsonSchema[Optional[Dict[str, Any]]]`
- **`speaker_grouping_shadow`** = `SkipJsonSchema[Optional[Dict[str, str]]]`
- **`speaker_grouping_shadow_expires_at`** = `SkipJsonSchema[Optional[float]]`
- **`_speaker_id_synthesized`** = `bool`
- **`_audio_capture_reason`** = `str`
- **`_capture_merge_proof`** = `Optional[CaptureWindowProof]`

### `capture_merge_proof(self) -> Optional[CaptureWindowProof]`

`@property`

### `capture_merge_proof(self, proof: Optional[CaptureWindowProof]) -> None`

`@capture_merge_proof.setter`

### `capture_window_reason(self) -> str`

`@property`

### `capture_window_reason(self, reason: str) -> None`

`@capture_window_reason.setter`

### `__init__(self, **data: Any)`

### `capture_window_bounds(self) -> Optional[Tuple[float, float]]`

### `assign_resolved_speaker(self, speaker_id: int, scope: str) -> None`

Adopt a conversation-wide speaker id; it is real diarization, not the SPEAKER_00 default.

### `get_timestamp_string(self, *, elapsed: bool = False) -> str`

### `segments_as_string(segments: List['TranscriptSegment'], include_timestamps: bool = False, user_name: Optional[str] = None, people: Optional[List[Person]] = None, elapsed_timestamps: bool = False) -> str`

`@staticmethod`

### `can_display_seconds(segments: List['TranscriptSegment']) -> bool`

`@staticmethod`

### `combine_segments(segments: List['TranscriptSegment'], new_segments: List['TranscriptSegment'], delta_seconds: int = 0, *, protected_segment_ids: Optional[set[str]] = None, speaker_bound_ids: Optional[set[int]] = None) -> CombineSegmentsResult`

`@staticmethod`

**Internal methods**

### `_serialize_internal_evidence(self, handler, info)`

`@model_serializer(mode='wrap')`

### `_clear_audio_capture_window(self) -> None`

### `_clear_audio_evidence(self) -> None`

### `_merge_audio_source(self, other: 'TranscriptSegment') -> None`

### `_merge_audio_capture_window(self, other: 'TranscriptSegment') -> None`

## class `ImprovedTranscriptSegment(BaseModel)`

- **`speaker_id`** = `int`
- **`text`** = `str`

## class `ImprovedTranscript(BaseModel)`

- **`result`** = `List[ImprovedTranscriptSegment]`

## Functions

### `strip_grouping_internal_fields(segment: Dict[str, Any]) -> None`

### `legacy_conversation_segment_id(conversation_id: str, index: int) -> str`

Stable IDs for legacy stored transcripts, shared by reads and manual writes.

### `transcript_segment_for_client(segment: Mapping[str, Any]) -> Dict[str, Any]`

## Internal functions

### `_sync_source_window(source: Any) -> Optional[Tuple[float, float]]`

Absolute ``(start, end)`` of a stored sync provenance marker, or None.
