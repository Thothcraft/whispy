# `database.speaker_auto_enroll`

<small>`database/speaker_auto_enroll.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/speaker_auto_enroll.py)</small>

Direct-document transactions for explicit, retained vector-only voice learning.

**`OWNER_INDEX`** = `'speaker_auto_enroll_people'`

**`PRIVACY_VERSION`** = `SPEAKER_PRIVACY_VERSION`

**`MAX_PEOPLE`** = `policy.MAX_PEOPLE`

**`MAX_SOURCE_PEOPLE`** = `32`


## Functions

### `audio_guard(uid: str, *, firestore_client: Any = None) -> dict`

### `authorize_audio(transaction, user_ref, user_doc, person_id, source, embedding, privacy_version, *, firestore_client) -> bool`

### `context(uid: str, *, firestore_client: Any = None) -> dict`

### `publish(uid: str, person_id: str, conversation_id: str, requested: list, evidence: dict, expected_updated_at: Any, generation: int | None, *, expected_privacy_version: int = 0, firestore_client: Any = None) -> bool`

### `update_privacy(uid: str, updates: dict, *, firestore_client: Any = None, operation_id: str | None = None) -> None`

Privacy opt-out clears the indexed pools in the same transaction as consent.

### `retract_conversation(uid: str, conversation_id: str, *, firestore_client: Any = None) -> None`

Fence further publication and retract every indexed contribution before deletion.

### `revoke_person(uid: str, person_id: str, *, firestore_client: Any = None) -> None`

Revoke cached authority and fence new publication before a person is hard-deleted.
