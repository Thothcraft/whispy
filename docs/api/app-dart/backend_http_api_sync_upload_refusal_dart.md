# `sync_upload_refusal.dart`

<small>`backend/http/api/sync_upload_refusal.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/sync_upload_refusal.dart)</small>

## class `SyncUploadRefusalBody`

Optional refusal metadata, separate from the authoritative HTTP failure.

## Functions

### `_optionalText(Object? value)`

### `decodeSyncUploadRefusal(http.Response response)`

Decode once. A malformed body is an explicit decode failure; the upload
caller still retains the HTTP refusal and its audio, with an unknown token.

### `syncUploadServerWaitReasonCode(http.Response response)`

The closed recording-scoped wait code from a 5xx upload body, else null.

### `syncUploadServerWaitSeconds(http.Response response)`

The server's per-recording pacing for a recording-scoped 5xx wait, else null.
