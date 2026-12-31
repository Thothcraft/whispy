# `server.thoth.inference`

<small>`server/thoth/inference.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/inference.py)</small>

OpenAI-compatible local transport. No proxy, redirects, hosted fallback or hosted key.

## Functions

### `endpoint(reason = False)`

### `local_endpoint(value)`

### `model(reason = False)`

### `structured(system, data, schema = None, fast = False)`

JSON from the reasoning model, or from the lightweight chat model when
``fast`` (interactive mapping that must not queue behind cognition).

### `async stream(messages)`
