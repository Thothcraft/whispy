# `database.owner_confirmation`

<small>`database/owner_confirmation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/owner_confirmation.py)</small>

Atomic, field-scoped issuance and delivery receipts for owner excerpts.

## Functions

### `record(uid: str, conversation_id: str, action: str, binding: dict, *, pcm_sha256: str = '', firestore_client = None) -> bool`

Claim the durable conversation quota, or stamp the exact shown/played card.
