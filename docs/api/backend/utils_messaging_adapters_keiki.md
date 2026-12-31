# `utils.messaging.adapters.keiki`

<small>`utils/messaging/adapters/keiki.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/adapters/keiki.py)</small>

Keiki external-harness adapter: Keiki owns the line, Omi runs the turn.

Keiki pushes one signed ``keiki.turn`` per debounced batch of contact messages and keeps
that turn open until Omi settles it. Every reply goes through the turn-scoped API under a
short-lived ``kts1`` credential signed with the agent's signing secret, so no turn token is
stored. The agent runs with ``midTurnStrategy: queue``: a newer message waits for the open
turn to settle, which keeps the inbox's per-chat FIFO the only ordering authority.

**`API_BASE`** = `'https://onkeiki.com/api/v1'`

**`SIGNATURE_TOLERANCE_SECONDS`** = `300`

**`CHANNEL_SERVICES`** = `{'imessage': frozenset({'imessage', 'sms', 'photon', 'linq'}), 'whatsapp': frozenset({'whatsapp'})}`

**`TAPBACKS`** = `{'love': '❤️', 'like': '👍', 'dislike': '👎', 'laugh': '😂', 'emphasize': '‼️', 'question': '❓'}`

**`_ATTACHMENT`** = `re.compile('attachment_id=')`

**`_ANNOTATION`** = `re.compile('\\[[^\\[\\]]*attachment_id=[^\\[\\]]*\\]')`


## class `KeikiClient`

- **`name`** = `'keiki'`

### `__init__(self, agent_id, signing_secret, *, transport, sleep, clock = time.time, api_base = API_BASE)`

### `verify(self, body, headers)`

### `turn_url(self, turn_id)`

### `async call(self, turn_id, path, body = None, *, idempotent = False)`

### `attachment_reference(self, turn_id, attachment_id)`

### `async download(self, reference)`

### `async upload(self, turn_id, artifact, data)`

### `async complete(self, turn_id, ok)`

**Internal methods**

### `_turn_of(self, reference)`

## class `KeikiAdapter(BaseAdapter)`

One Omi channel served by one Keiki agent in external push mode.

- **`render`** = `IMessageAdapter.render`
- **`item_presentation`** = `IMessageAdapter.item_presentation`

### `__init__(self, channel, client: KeikiClient, *, max_ratio = 3, **kwargs)`

### `verify_webhook(self, body, headers)`

### `parse(self, body)`

### `async download(self, attachment)`

### `async unhandled(self, body)`

### `async settled(self, message, ok)`

### `async typing(self, message, active = True)`

### `async send(self, message, *, text = None, artifact = None, draft = False, link = None)`

### `async action(self, message, action, value)`

### `tools(self, sink)`

**Internal methods**

### `_turn(self, body)`

A verified turn addressed to this agent, or None for any other event.

### `_answerable(self, turn)`

### `_attachments(self, turn_id, spoken)`

## Functions

### `turn_auth(signing_secret, agent_id, turn_id, *, now = None)`

The documented ``kts1`` bearer: HMAC of the compact JSON payload, valid five minutes.

## Internal functions

### `_signatures(value)`
