# `utils.messaging.identity`

<small>`utils/messaging/identity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/identity.py)</small>

Pure, stable provider identity keys shared by storage and admission.

## Functions

### `key(*parts)`

### `advances_inbound_head(message, prior)`

Provider time orders messages; Telegram IDs resolve its one-second clock ties.
