# `utils.webhooks`

<small>`utils/webhooks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/webhooks.py)</small>

**`_DEV_WEBHOOK_RETRY_DELAYS`** = `(1.0, 5.0, 30.0)`

**`_DEV_WEBHOOK_NO_RETRY_STATUSES`** = `frozenset(range(400, 500)) - {408, 429}`

**`_AUDIO_BYTES_WEBHOOK_CHUNK_SECONDS`** = `1`

**`_AUDIO_BYTES_WEBHOOK_MIN_SAMPLE_RATE`** = `1000`

**`_AUDIO_BYTES_WEBHOOK_MAX_SAMPLE_RATE`** = `192000`

**`_HTTP_WEBHOOK_URL_RE`** = `re.compile('^https?://(?:(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\\.)+[A-Za-z]{2,}|localhost|\\d{1,3}(?:\\.\\d{1`

**`_UID_RE`** = `re.compile('^[A-Za-z0-9_-]{1,128}$')`

**`_SAMPLE_RATE_RE`** = `re.compile('^[1-9]\\d{2,5}$')`


## Functions

### `async conversation_created_webhook(uid, memory: Conversation)`

### `async day_summary_webhook(uid, summary: str, summary_json: Optional[dict] = None)`

Send the daily summary to the developer webhook.

``summary`` is the legacy ``str(summary_data)`` Python repr field, kept
for backward compatibility. ``summary_json`` is the same payload as a
real JSON object — receivers should prefer it going forward; the
legacy ``summary`` field will be deprecated in a future release.

### `async realtime_transcript_webhook(uid, segments: List[dict], *, client_kind: ClientKind = 'unknown')`

### `get_audio_bytes_webhook_seconds(uid: str)`

### `async send_audio_bytes_developer_webhook(uid: str, sample_rate: int, data: bytearray)`

### `async button_event_webhook(uid: str, *, button_event: str, device_id: str, event_id: str, timestamp: str, session_id: Optional[str] = None) -> None`

Forward an opt-in hardware button gesture to the developer webhook (#11719).

### `webhook_first_time_setup(uid: str, wType: WebhookType) -> bool`

### `send_webhook_notification(user_id: str, message: str)`

## Internal functions

### `_is_deterministic_rejection(status_code: int) -> bool`

### `async _get_audio_bytes_send_lock(uid: str) -> asyncio.Lock`

### `async _get_button_event_send_lock(uid: str, device_id: str) -> asyncio.Lock`

### `_is_valid_audio_bytes_webhook_url(url: str) -> bool`

### `_is_valid_audio_bytes_payload_fields(uid: str, sample_rate: int) -> bool`

### `_audio_bytes_chunk_size(sample_rate: int) -> int`

### `_iter_audio_bytes_chunks(data: bytearray | bytes, sample_rate: int) -> Iterable[bytes]`

### `_get_dev_webhook_retry_delays() -> tuple[float, ...]`

### `_append_query_params(url: str, params: dict) -> str`

### `_redact_webhook_url(url: str) -> str`

Keep the destination visible without logging URL credentials or query secrets.

### `async _post_dev_webhook(webhook_name: str, webhook_url: str, *, retry_delays: Optional[tuple[float, ...]] = None, idempotency_key: Optional[str] = None, dlq_uid: Optional[str] = None, **request_kwargs)`

### `async _handle_dev_webhook_disable(uid: str, wtype: str, should_disable: bool)`

### `_build_conversation_webhook_payload_sync(uid: str, memory: Conversation) -> dict`

### `async _button_event_webhook_serialized(uid: str, *, button_event: str, device_id: str, event_id: str, timestamp: str, session_id: Optional[str] = None) -> None`
