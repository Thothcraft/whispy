# `utils.messaging.memory_privacy`

<small>`utils/messaging/memory_privacy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/memory_privacy.py)</small>

Keep private memories out of chat-app retrieval. The app surface is unchanged.

A channel turn withholds a memory when the link's keep-private-in-app setting is on
(the default). That covers memories the user marked private and rows carrying a
restricted sensitivity label (health, money, credentials, and the rest of that set).

**`_RESTRICTED`** = `{label.lower() for label in RESTRICTED_SENSITIVITY_LABELS}`


## Functions

### `channel_private_filter_active(configurable = None) -> bool`

### `is_channel_private_memory(memory) -> bool`

### `omit_channel_private(rows, configurable = None)`
