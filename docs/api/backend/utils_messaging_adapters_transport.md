# `utils.messaging.adapters.transport`

<small>`utils/messaging/adapters/transport.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/adapters/transport.py)</small>

Bounded provider IO. Exceptions contain no URL, token, body or message content.

## class `ProviderError(RuntimeError)`

### `__init__(self, message, *, status_code = None, rendering_rejected = False)`

## class `DeliveryUncertain(ProviderError)`

The provider may have accepted the send; operator reconciliation required.

- **`reason`** = `'delivery_uncertain'`

## class `ProviderLogFilter(logging.Filter)`

### `filter(self, record)`

## class `Transport`

### `__init__(self)`

### `async request(self, method, url, **kwargs)`

### `async download(self, url, *, allowed_hosts, max_bytes = 20000000, headers = None)`

## Functions

### `async request_json(transport, method, url, *, idempotent = False, sleep = asyncio.sleep, before_request = None, before_attempt = None, **kwargs) -> dict[str, Any]`
