# `utils.messaging.adapters.base`

<small>`utils/messaging/adapters/base.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/adapters/base.py)</small>

Shared adapter mechanics; all tool sends are bound to the current reply sink.

## class `BaseAdapter`

- **`channel`** = `str`

### `__init__(self, *, transport = None, ledger = None, media = None, sleep = asyncio.sleep)`

### `async admitted(self, message)`

### `async prepare(self, message, uid, session, guard)`

### `async pace(self, chat, interval = 1.05)`

### `async reply_target(self, message)`

### `operation(self, message, label)`

### `tools(self, sink)`

### `async owned_bytes(self, artifact)`
