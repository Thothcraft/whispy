# `database.speaker_evidence`

<small>`database/speaker_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/speaker_evidence.py)</small>

Encrypted, compressed evidence under the owning conversation, without changing its revision.

**`MAX_ENCODED_BYTES`** = `750000`

**`MAX_DECODED_BYTES`** = `16000000`


## Functions

### `store_evidence(uid: str, conversation_id: str, evidence: SpeakerEvidence, *, expected_updated_at: Any = None, firestore_client: Any = None) -> None`

### `get_evidence(uid: str, conversation_id: str, *, firestore_client: Any = None) -> SpeakerEvidence | None`

## Internal functions

### `_ref(uid: str, conversation_id: str, firestore_client: Any)`
