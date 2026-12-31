# `utils.messaging.adapters.runtime`

<small>`utils/messaging/adapters/runtime.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/adapters/runtime.py)</small>

Explicit opt-in construction and restart recovery, with no import-time IO.

## Functions

### `configured_adapters()`

### `async recover_pending(gateways, stop, *, interval = 30)`

### `async start_adapters(register)`

## Internal functions

### `_keiki_adapter(channel)`

One Keiki agent per channel: each has its own dispatch URL and signing secret.
