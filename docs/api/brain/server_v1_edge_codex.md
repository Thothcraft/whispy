# `server.v1.edge_codex`

<small>`server/v1/edge_codex.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/edge_codex.py)</small>

Client for the dedicated host-local Codex process.

## class `CodexBusy(RuntimeError)`

The inference queue cannot currently accept this work.

## class `_NoRedirect(HTTPRedirectHandler)` *(internal)*

### `redirect_request(self, req, fp, code, msg, headers, newurl)`

## Functions

### `async complete(prompt: str, *, background: bool = False, effort: str = 'low', schema: dict | None = None) -> str`

## Internal functions

### `_complete(prompt: str, background: bool, effort: str, schema: dict | None) -> str`
