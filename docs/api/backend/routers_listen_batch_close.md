# `routers.listen.batch_close`

<small>`routers/listen/batch_close.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/batch_close.py)</small>

Archive barrier and metadata attachment before durable batch handoff.

## Functions

### `async resumable_after_drop(host: Any, conversation_id: str, row: dict | None, *, quiet_owned: bool) -> bool`

With the reconnect protocol on, a phone socket drop is not a stop: the app reconnects.

The caller only consults this when LISTEN_BATCH_RECONNECT_ENABLED is on.

With a quiet check owning the capture, commit this socket's audio tail without
the close barrier and keep it open. Otherwise the caller finalizes as before.

### `async close_batch_archive(host: Any, conversation_id: str, data: dict[str, Any]) -> dict[str, Any] | None`
