# `server.thoth.runtime`

<small>`server/thoth/runtime.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/runtime.py)</small>

## class `Runtime`

### `__init__(self, owner, directory = None)`

### `start(self)`

### `trigger(self, reason)`

### `async reason_for(self, turn)`

### `async loop(self)`

### `async close(self)`

**Internal methods**

### `async _cycle(self, reasons, question = '')`

## Functions

### `current(user = None)`

### `async serve(app, resolve_owner)`

One process holds the owner ledger. Enrollment can complete after boot.
