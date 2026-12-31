# `server.v1.local_activity`

<small>`server/v1/local_activity.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/local_activity.py)</small>

Read local activity collectors without exposing their raw source records.

## class `_NoRedirect(HTTPRedirectHandler)` *(internal)*

### `redirect_request(self, req, fp, code, msg, headers, newurl)`

## Functions

### `activitywatch(base, start)`

### `kismet(base, start, token)`

### `room_predictions(base, start, token)`

Backfill bounded model evidence from an explicitly configured room node.

### `async collect_activity(start)`

## Internal functions

### `_json(url, *, headers = None, body = None)`
