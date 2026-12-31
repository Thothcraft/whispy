# `database.conversation_recorded_time`

<small>`database/conversation_recorded_time.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_recorded_time.py)</small>

Recording read projection and the attach-before-create membership handshake.

## Functions

### `hydrate(data)`

Derive legacy fields in memory; reads never write a backfill.

### `adopt_membership(transaction, user_ref, payload)`

### `create_if_absent(uid, payload, *, firestore_client, stage_identity = None)`

### `stamp_for_write(data)`
