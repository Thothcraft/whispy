# `thoth.daemon.brain_ws`

<small>`thoth/daemon/brain_ws.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/daemon/brain_ws.py)</small>

Outbound Brain WebSocket — the node's cloud control channel.

One connection to ``wss://<brain>/v1/node/ws?device_id=…&token=…``
(CONTRACT §2):

- ``api_request`` frames are executed against the node's own local API
  over loopback HTTP (auth: ``local_token``) and answered with
  ``api_response`` — the portal↔node command tunnel.
- ``event``/``room_changed``/``metadata`` frames are pushed upstream;
  when the socket is down the daemon falls back to ``POST /v1/events``
  via :meth:`BrainWSClient.send_event`.

Reconnects with 1→30 s backoff. The whole channel is best-effort: an
unreachable Brain must never disturb local sensing, so every failure is
absorbed at debug level.

**`_BACKOFF_MIN_S`** = `1.0`

**`_BACKOFF_MAX_S`** = `30.0`


## class `BrainWSClient`

Daemon-owned WS client; started only when a device token exists.

### `__init__(self, daemon: Any, api_base: str, local_token: str, brain_url: str, device_id: str, device_token: str)`

### `start(self) -> 'BrainWSClient'`

### `connected(self) -> bool`

`@property`

### `stop(self) -> None`

### `send_event(self, kind: str, data: Dict[str, Any]) -> bool`

Push a node→Brain frame; REST ``POST /v1/events`` fallback.

Frame shape per CONTRACT §2: trigger fires ride
``{"type":"event","kind":…}``; room/metadata deltas ride
``{"type":"room_changed"|"metadata"}``.
Returns True when the frame went over the socket.

### `send_frame(self, frame: Dict[str, Any]) -> bool`

Enqueue a typed frame (e.g. ``observation_batch``).

Returns False when the socket is down — callers that need
reliability (the observation spool) keep items pending and retry
on the next flush. Send confirmation arrives via the daemon's
``_observation_batch_sent``/``_observation_batch_failed`` hooks
driven from :meth:`_drain`.

### `dispatch_api(self, method: str, path: str, body: Optional[Any]) -> Dict[str, Any]`

Execute a relayed request against the local API over loopback.

Runs the real HTTP surface (auth, exposure filters and all), so a
relayed GET is byte-identical to a local one.

**Internal methods**

### `_enqueue(self, frame: Dict[str, Any]) -> bool`

### `_post_event(self, kind: str, data: Dict[str, Any]) -> None`

Detached REST fallback — never stalls the SMA loop.

### `_run(self) -> None`

### `async _main(self) -> None`

### `async _session(self) -> None`

### `async _drain(self, ws) -> None`

### `async _on_message(self, ws, raw: Any) -> None`

## Internal functions

### `_ws_url(brain_url: str, device_id: str, token: str) -> str`
