# `utils.manual_speaker_assignments`

<small>`utils/manual_speaker_assignments.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/manual_speaker_assignments.py)</small>

Manual identity policy shared by transactional transcript writers.

The receipt authorizes best-effort teaching; it is not an enrollment job.
Inference must never create or replace these explicit user decisions.

**`TEACHING_CANDIDATE_LIMIT`** = `3`

**`LIVE_TRANSCRIPT_REPLAY_RECEIPT_COMMIT_LIMIT`** = `2`

**`LIVE_TRANSCRIPT_REPLAY_RECEIPT_BATCH_LIMIT`** = `128`

**`LIVE_MERGE_ANCHOR_MAX_GAP_SECONDS`** = `3.0`

**`LIVE_TRANSCRIPT_REPLAY_RECEIPT_LIMIT`** = `LIVE_TRANSCRIPT_REPLAY_RECEIPT_COMMIT_LIMIT * LIVE_TRANSCRIPT_REPLAY_RECEIPT_BATCH_LIMIT`

**`REJECTION_KINDS`** = `('not_me', 'not_person', 'not_a_person')`


## class `LiveTranscriptReplayReceipt(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`commits`** = `list[Annotated[list[StrictStr], Field(max_length=LIVE_TRANSCRIPT_REPLAY_RECEIPT_BATCH_LIMIT)]]`

## class `LiveTranscriptMerge`

Accepted storage payload and client delta from one transaction attempt.

Decorators: `dataclass(frozen=True)`

- **`segments`** = `list[dict]`
- **`updated_ids`** = `set[str]`
- **`removed_ids`** = `list[str]`
- **`absorbed_into`** = `dict[str, str]`
- **`capture_reasons`** = `dict[str, str]`
- **`created_ids`** = `set[str]`
- **`capture_proofs`** = `dict[str, CaptureWindowProof]`

### `with_segments(self, segments: list[dict]) -> 'LiveTranscriptMerge'`

## Functions

### `manual_owner_reserved(receipt: Mapping) -> bool`

Whole-voice owner decisions reserve the owner; excerpt decisions do not.

### `teaching_segment_ids(segments: list[dict], resolved: list[str], limit: int = TEACHING_CANDIDATE_LIMIT) -> list[str]`

Longest labeled clips first, capped so extraction never walks the whole speaker cluster.

### `recording_voice_key(scope: str, label: str) -> str`

### `recording_voice_decision(segment: Mapping, receipt: Mapping) -> Optional[dict]`

### `manual_assignment_decision(segment: Mapping, receipt: Mapping, rejected: Optional[dict] = None) -> Optional[dict]`

The same winning scoped receipt governs projection and correction scoring.

### `apply_manual_assignments(segments: list[dict], receipt: dict) -> list[dict]`

### `manual_rejected_speakers(receipt: Mapping) -> dict`

speaker_id -> its winning rejection decision, per the manual receipt.

Thin alias: the walker is shared with the ``Conversation`` wire projection
(``models.speaker_exclusion``) so writers and clients can never disagree on
which voices a receipt still excludes.

### `remap_absorbed_receipt(receipt: dict, absorbed_into: dict[str, str]) -> dict`

Move segment overrides from absorbed ids onto the surviving segment.

### `normalize_rejection(rejection: Optional[dict]) -> Optional[dict]`

Validate the kind and keep ``person_id`` only where it binds a person.

### `validate_assignment_range(time_range: Optional[tuple[float, float]]) -> None`

### `segment_in_assignment_range(segment: dict, time_range: tuple[float, float]) -> bool`

Only complete segments within [start, end), in conversation-offset seconds.

### `donor_selected_ids(source_segments: list, *, segment_ids = None, speaker_id = None, segment_index = None, strict_speaker = False, time_range = None) -> list`

Translate ids targeted at a merged-away donor into surviving segment ids.

Every requested id must exist on the donor, or the whole edit fails.
Rejections additionally require the ids to be the donor's own records of the
requested speaker; positive assigns tolerate the donor's stale numbering.

### `assignment_segments(conversation: Mapping[str, Any]) -> list[dict]`

Use the same stable legacy identities for projection and receipt writes.

### `manual_assignment(conversation: dict, *, person_id: Optional[str], is_user: bool, segment_ids: Optional[list[str]] = None, speaker_id: Optional[int] = None, segment_index: Optional[int] = None, use_for_speech_training: bool = True, rejection: Optional[dict] = None, time_range: Optional[tuple[float, float]] = None, segment_only: bool = False) -> tuple[list[dict], dict, list[str], set[str]]`

### `acknowledged_teaching(conversation: dict, person_id: str, segment_ids: list[str]) -> bool`

Only a persisted manual decision can authorize the delayed socket attempt.

### `replay_receipt_commits(payload: Mapping[str, Any], document_path: str) -> list[list[str]]`

### `merge_live_segments(persisted: list[dict], fresh: list[dict], receipt: dict, *, absorbed_ids: Optional[list[str]] = None, capture_reasons: Optional[dict[str, str]] = None, capture_proofs: Optional[dict[str, CaptureWindowProof]] = None) -> LiveTranscriptMerge`

Plan only the mutable tail and fresh batch against the transaction's receipt.

Reconstruct models on every attempt: combine_segments mutates its inputs.
Historical segments stay dictionaries, avoiding full model hydration per tick.

### `manual_voice_decision(receipt: Mapping, speaker_id: int, scope: Optional[str]) -> Optional[Mapping]`

Winning explicit voice decision for the live reader, on its current scope.

## Internal functions

### `_receipt_section(receipt: object, key: str) -> Mapping`

A stored receipt is user data: a wrong-typed section must not crash the reader.

### `_live_merge_anchor(persisted: list[dict], fresh: list[dict]) -> int`

Index of the stored segment a fresh batch continues (the tail unless it landed behind it).

Replayed words can land behind newer text from another provider. Merging them against
the timeline tail never succeeds, so every word would stay its own stored line.

### `_kept_capture_proofs(segments: list[TranscriptSegment], result: list[dict], capture_proofs: Optional[dict[str, CaptureWindowProof]], *, behind_tail: bool) -> dict[str, CaptureWindowProof]`

Proofs for the next merge: the tail's, plus the anchor's when the batch landed behind it.
