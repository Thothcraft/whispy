# `thoth.gateway`

<small>`thoth/gateway.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/gateway.py)</small>

Room1 is a client of the owner's Brain; its local memory is offline-only.

## class `NoRedirect(urllib.request.HTTPRedirectHandler)`

### `redirect_request(self, req, fp, code, msg, headers, newurl)`

## class `Gateway`

### `__init__(self)`

### `configured(self)`

`@property`

### `request(self, route, body = None, raw = None, timeout = 25)`

### `transcribe(self, audio)`

### `speak(self, text)`

### `chat(self, text, turn_id = None)`

### `offline_allowed()`

`@staticmethod`
