# `utils.messaging.outbound`

<small>`utils/messaging/outbound.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/outbound.py)</small>

All adapter sends pass through the same policy, including drafts and artifacts.

## class `ChannelReplySink`

### `__init__(self, adapter, message, *, kind: SendClass = 'reply', guard = None, reply_target = None)`

### `response(self, stream, *, media_type)`

### `async action(self, action, value)`

### `async typing(self, active = True)`

### `async text(self, delta)`

### `async artifact(self, artifact: Artifact)`

### `async finish(self, text)`

### `async receipt(self, receipt)`

### `async edit_receipt(self, result)`

### `async finish_payload(self, response)`

**Internal methods**

### `async _send(self, *, text = None, artifact = None, draft = False, link = None)`

## Functions

### `authorize_send(capabilities: ChannelCapabilities, kind: SendClass, last_inbound, *, now = None, template = False)`
