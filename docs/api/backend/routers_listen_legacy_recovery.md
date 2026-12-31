# `routers.listen.legacy_recovery`

<small>`routers/listen/legacy_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/legacy_recovery.py)</small>

Pinned pre-recovery receiver paths (STT_FAILOVER_RECOVERY_ENABLED off).

Bodies are the pinned main versions of the gated ``ListenReceiver`` methods,
held as unbound functions taking ``self``. Module-level helpers resolve through
the ``receiver`` module object so existing monkeypatches keep applying; ``self``
calls go back through the receiver's gated dispatch.

## Functions

### `async failover_stt_socket(self: Any) -> bool`

Serialize monitor/send-path failover so only one replacement is adopted.

### `async rebuild_stt_socket_locked(self: Any) -> bool`

### `async monitor_stt_death(self: Any) -> None`

Terminate the client session promptly when the provider STT socket dies.

The receive loop only observes provider death while flushing a client
audio buffer (``_flush_stt_buffer`` → ``live_stt_socket_is_dead``), so a
clean upstream close with no further client audio could hold the mobile
socket in the "Listening" state until the 300s ``ws_receive_timeout``.
This frame-independent poll drives the same idempotent terminal path
(``stt_failed`` + WebSocket 1011) as soon as the death latch flips (#10028).

### `async flush_stt_buffer(self: Any, buffer: bytearray, *, force: bool = False) -> None`

## Internal functions

### `_finishing(socket: Any) -> bool`

main's socket_is_finishing also honored the raw ``_finishing`` latch.
