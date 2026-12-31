# `utils.messaging.album_turn`

<small>`utils/messaging/album_turn.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/album_turn.py)</small>

Incremental album media preparation before the inbox generation fence.

Keep media/decoder imports on the channel worker path; storage admission imports
only the pure album merge rules, including on services without channel adapters.

**`VOICE_DISABLED_REPLY`** = `'Voice notes are turned off for this chat. Send a text message instead.'`


## Functions

### `inbox_message(payload)`

### `async prepare_for_generation(adapter, store, path, message, uid, session, guard, *, allow_voice = True)`
