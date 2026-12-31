# `whispy.whispy.cloud.thoth`

<small>`whispy/whispy/cloud/thoth.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/cloud/thoth.py)</small>

Thin client for a personal Edge Brain. Holds no persona, history or model.

## class `_NoRedirect(urllib.request.HTTPRedirectHandler)` *(internal)*

### `redirect_request(self, req, fp, code, msg, headers, newurl)`

## class `Thoth`

### `__init__(self, http, source: str = 'sdk')`

### `state(self)`

### `context(self)`

### `interests(self)`

### `runs(self)`

### `configure(self, **changes)`

### `delegate(self, prompt, *, plugin = 'coding', run_id = None)`

### `observe(self, kind, content, *, significant = False, event_id = None)`

### `interrupt(self, turn_id = None)`

### `turn(self, text, *, turn_id = None, complex = False)`

### `ask(self, text, *, turn_id = None, complex = False)`

### `subscribe(self, after: Optional[int] = None, *, turn_id = None) -> Iterator[dict]`

SSE with bounded reconnects. Save seq and pass it as after to resume.

**Internal methods**

### `_headers(self, accept)`

### `_call(self, method, path, body = None)`
