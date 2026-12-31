# `routers.listen.local_preview`

<small>`routers/listen/local_preview.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/local_preview.py)</small>

Mobile local-preview lane: batch-lane phones render their own live preview.

A client that declares `local_preview=enabled` renders an on-device streaming
preview and journals every pendant frame through the mobile Standard batch
route (lossless WAL, `/v2/sync-local-files`, batch record). When this session
admits it, listen tells the client so on `ready` / `mobile_batch_admission`,
and defers the cloud provider stream until audio actually reaches the socket.
Audio the journal refuses still arrives here and gets today's live transcript.

Realtime apps and webhooks degrade for these sessions by ruling (David,
2026-10-25): integrations do not keep a cloud stream open.

**`OMI_LISTEN_DEFERRED_STREAM_OPEN_SECONDS`** = `Histogram('omi_listen_deferred_stream_open_seconds', 'Seconds from a deferred cloud live STT stream opening to session t`

**`OMI_LISTEN_LOCAL_PREVIEW_ENGINE_UNAVAILABLE_TOTAL`** = `Counter('omi_listen_local_preview_engine_unavailable_total', 'Granted local-preview sockets reporting no usable phone sp`

**`ADMITTED`** = `LocalPreviewOutcome.ADMITTED.value`

**`REASONS`** = `frozenset((outcome.value for outcome in LocalPreviewOutcome)) - {LocalPreviewOutcome.UNKNOWN.value}`


## Functions

### `local_preview_reason(host) -> str`

Why this session does or does not run the local-preview lane.

### `admit_local_preview(host) -> bool`

Pin the session's decision once, before STT initialization. Never raises.

### `renew_local_preview(host) -> bool`

Lease renewal: the kill switch revokes mid-session; nothing else re-admits.

### `note_deferred_stream_closed(receiver) -> None`

At teardown, observe once how long a deferred open kept a stream: a stop-time flush reads seconds.

### `rescind_local_preview(host, payload) -> bool`

Count once per granted socket and revoke one-way, including lease renewal.

### `revoke_local_preview(host, *, reason: str) -> None`

Share the one-way state transition for engine failure and lease revocation.

### `batch_only_live_path(host) -> bool`

Revoked grants suppress the normal stream only with durable batch custody.

### `restore_non_preview_path(receiver) -> None`

Keep owned captures batch-only; unowned captures retain their normal live path.

### `record_cloud_live_saved_seconds(receiver, request, decoded_audio_bytes: int) -> None`

Provider stream seconds this session's policy mode would not have spent. Telemetry only.

### `close_rescinded_stream(receiver) -> None`

Retire any journal-refusal carve-out before a visible-only stream can open.
