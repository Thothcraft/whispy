# `models.speaker_evidence`

<small>`models/speaker_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/speaker_evidence.py)</small>

Contract for per-conversation speaker evidence (refactor lane L2; consumers L3, L4, L5).

The speaker identity service is the only producer. Segment labels (``is_user``,
``person_id``) are a projection of this record plus the manual receipt, computed in
one place. Consumers read candidates and bands; they never re-threshold scores.

**`OWNER`** = `'owner'`


## class `SpeakerCandidate(BaseModel)`

A person this voice may be. ``person_id`` is ``owner`` for the account holder.

- **`person_id`** = `str`
- **`name`** = `Optional[str]`
- **`probability`** = `float`
- **`band`** = `Band`
- **`source`** = `CandidateSource`
- **`label_eligible`** = `bool`
- **`segment_ids`** = `Optional[List[str]]`

## class `VoiceCluster(BaseModel)`

One voice across every scope (live, sync, batch, final pass) of the conversation.

- **`id`** = `str`
- **`segment_ids`** = `List[str]`
- **`speech_seconds`** = `float`
- **`speaker_id`** = `Optional[int]`
- **`speaker_id_scope`** = `Optional[str]`
- **`candidates`** = `List[SpeakerCandidate]`

### `best(self) -> Optional[SpeakerCandidate]`

`@property`

## class `ClusterSimilarity(BaseModel)`

- **`a`** = `str`
- **`b`** = `str`
- **`similarity`** = `float`

## class `EvidenceSegment(BaseModel)`

Receipt keys only; no transcript or audio is duplicated into evidence.

- **`id`** = `str`
- **`speaker_id`** = `Optional[int]`
- **`speaker_id_scope`** = `Optional[str]`

## class `SpeakerEvidence(BaseModel)`

- **`version`** = `Literal[1]`
- **`status`** = `EvidenceStatus`
- **`policy_version`** = `str`
- **`participant_count_hint`** = `Optional[int]`
- **`owner_anchor`** = `Optional[Literal['voiceprint', 'near_field', 'channel', 'none']]`
- **`clusters`** = `List[VoiceCluster]`
- **`similarities`** = `List[ClusterSimilarity]`
- **`segments`** = `List[EvidenceSegment]`
- **`abstentions`** = `List[str]`
