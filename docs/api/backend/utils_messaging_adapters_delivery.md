# `utils.messaging.adapters.delivery`

<small>`utils/messaging/adapters/delivery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/adapters/delivery.py)</small>

Content-free durable receipts and a transactional iMessage send/receive guard.

## class `DeliveryLedger`

### `__init__(self, store = None)`

### `inbound(self, message)`

### `reserve(self, message, operation, *, ratio = None, retry_reserved = False)`

### `accepted(self, message, operation, provider_id, *, message_sent = False)`

### `async has_outbound(self, message)`

### `async receive(self, message)`

### `async begin(self, message, operation, **kwargs)`

### `async commit(self, message, operation, provider_id, *, message_sent = False)`

**Internal methods**

### `_chat(self, message)`
