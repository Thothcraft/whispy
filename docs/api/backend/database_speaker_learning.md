# `database.speaker_learning`

<small>`database/speaker_learning.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/speaker_learning.py)</small>

Version-fenced voice-learning state writes on person documents.

The speaker-learning attempt snapshot is fenced by the person document's
`updated_at`: a concurrent relabel bumps it, so a stale attempt's diagnostic
write is dropped. The write never touches `updated_at` itself — bumping it
would invalidate the snapshot the attempt legitimately published against.

## Functions

### `update_person_voice_learning(uid: str, person_id: str, expected_updated_at: Any, *, outcome: str, state: str, speech_seconds: Optional[float], needed_seconds: Optional[float], firestore_client: Optional[Any] = None) -> Optional[bool]`

Persist a bounded voice-learning outcome and its public state.

Returns ``True`` on write, ``False`` when the snapshot is stale (relabel
since the attempt read the person), ``None`` when the person is gone.

## Internal functions

### `_update_voice_learning_transaction(transaction: Any, person_ref: Any, user_ref: Any, expected_updated_at: Any, outcome: str, state: str, speech_seconds: Optional[float], needed_seconds: Optional[float]) -> Optional[bool]`

`@transactional`
