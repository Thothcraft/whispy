# `utils.messaging.adapters.linq`

<small>`utils/messaging/adapters/linq.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/adapters/linq.py)</small>

Linq implementation behind a replaceable iMessage provider interface.

**`_LINK_CODE`** = `re.compile('(?<![A-Fa-f0-9])([A-Fa-f0-9]{32})(?![A-Fa-f0-9])')`


## class `IMessageProvider(Protocol)`

- **`name`** = `str`

### `verify(self, body, headers) -> bool`

### `parse(self, body) -> tuple[ChannelMessage, ...]`

### `async send(self, chat, parts, operation, *, reply_to = None) -> dict[str, Any]`

### `async typing(self, chat, active) -> None`

### `async react(self, message_id, reaction) -> dict[str, Any]`

### `async upload(self, artifact, data) -> str`

### `async download(self, attachment) -> bytes`

### `async contact(self, chat) -> dict[str, Any]`

## class `LinqProvider`

- **`name`** = `'linq'`
- **`base_url`** = `'https://api.linqapp.com/api/partner/v3'`

### `__init__(self, api_key, webhook_secret, *, transport, sleep, clock = time.time, upload_hosts = ())`

### `verify(self, body, headers)`

### `parse(self, body)`

### `async api(self, method, path, *, body = None, idempotent = False, before_request = None)`

### `async send(self, chat, parts, operation, *, reply_to = None)`

### `async typing(self, chat, active)`

### `async react(self, message_id, reaction)`

### `async contact(self, chat)`

### `async download(self, attachment)`

### `async upload(self, artifact, data)`

## class `IMessageAdapter(BaseAdapter)`

- **`channel`** = `'imessage'`

### `__init__(self, provider: IMessageProvider, *, max_ratio = 3, contact_card = False, **kwargs)`

### `verify_webhook(self, body, headers)`

### `parse(self, body)`

### `render(self, text)`

### `async item_presentation(self, message, text, items)`

### `async typing(self, message, active = True)`

### `async download(self, attachment)`

### `async send(self, message, *, text = None, artifact = None, draft = False, link = None)`

### `async action(self, message, action, value)`

### `tools(self, sink)`

## Functions

### `link_code(text: str) -> str | None`

One 32-hex code anywhere in the text. Extra codes are not a link.

## Internal functions

### `_message_clock(data, *, now = None)`
