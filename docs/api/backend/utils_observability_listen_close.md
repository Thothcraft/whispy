# `utils.observability.listen_close`

<small>`utils/observability/listen_close.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/listen_close.py)</small>

Listen websocket close outcomes: who closed the socket, with which code, while cap-held or not.

A client-reported 1006 means no close frame reached the client. This counter is the server-side
half: the first close the server observed (a client disconnect frame read by receive, or a server
close that returned) and the code it carried, recorded once per session at teardown. A sender's
WebSocketDisconnect is not an observation: Starlette maps every send-side OSError to 1006.

Labels are closed vocabularies only; never uid, session or conversation identifiers. Raw close
codes fold into ``CODE_CLASSES``, so application codes (4xxx, 1008, 1003) count as ``other``.

**`CODE_CLASSES`** = `('1000', '1001', '1006', '1011', 'other')`

**`INITIATORS`** = `('client', 'server', 'unknown')`

**`HELD`** = `('true', 'false')`

**`CLOSE_FRAME_DRAIN_SECONDS`** = `0.25`

**`LISTEN_WS_CLOSE_TOTAL`** = `Counter('omi_listen_ws_close_total', 'Listen websocket sessions by first observed close code class, initiator and cap-he`

**`LISTEN_WS_CLOSE_FINALIZE_SECONDS`** = `Histogram('omi_listen_ws_close_finalize_seconds', 'Seconds from the first observed listen websocket close to the end of `


## Functions

### `no_audio_close_reason(state: Any) -> ListenNoAudioCloseReason`

Bucket the first close the server observed for a session that never sent audio. Never raises.

A client frame with 1000/1001 is a normal close; any other client code (1005, 1006, 1011, app
codes) is abnormal. A server-initiated close is one the server issued. With no observed frame
and no server close, the bucket is no_close_frame. ``never_accepted`` is not decided here: the
teardown seam only runs for sessions that reached the runtime.

### `close_code_class(code: Any) -> str`

### `note_ws_close(state: Any, initiator: str, code: Any) -> None`

Remember the first close the server observed; later observations of the same end are echoes.

### `record_listen_ws_close(state: Any, *, held: bool, teardown_started_at: float) -> None`

Count one ended session. Never raises: telemetry must not fail teardown.
