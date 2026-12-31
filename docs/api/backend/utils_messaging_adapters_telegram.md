# `utils.messaging.adapters.telegram`

<small>`utils/messaging/adapters/telegram.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/adapters/telegram.py)</small>

Official Telegram Bot API adapter; private, non-bot senders only.

## class `TelegramAdapter(BaseAdapter)`

- **`channel`** = `'telegram'`
- **`provider`** = `'telegram'`
- **`typing_interval`** = `4`

### `__init__(self, token, webhook_secret, *, streaming: Literal['draft', 'edit', 'none'] = 'draft', shared_pacing = False, **kwargs)`

### `verify_webhook(self, body, headers)`

### `parse(self, body)`

### `render(self, text)`

### `async api(self, method, body, *, files = None, idempotent = False, threading = True)`

### `async typing(self, message, active = True)`

### `async download(self, attachment)`

### `async send(self, message, *, text = None, artifact = None, draft = False)`

### `item_buttons(self, items)`

### `receipt_buttons(self, receipt)`

### `async acknowledge(self, message)`

### `async edit_receipt(self, message, result)`

### `async action(self, message, action, value)`

## Functions

### `replace_attachment_voice(attachment)`
