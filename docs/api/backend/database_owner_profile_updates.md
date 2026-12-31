# `database.owner_profile_updates`

<small>`database/owner_profile_updates.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/owner_profile_updates.py)</small>

Missing owner print repair on the authoritative customer data plane.

## Functions

### `get_user_speaker_embedding_recovery_state(uid: str)`

Existing owner publication timestamp and vector, observed before repair.

### `recover_user_speaker_embedding(uid: str, embedding: list, *, expected_updated_at) -> bool`

Repair only an unchanged missing vector; enrollment/teaching/deletion win.
