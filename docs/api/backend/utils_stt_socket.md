# `utils.stt.socket`

<small>`utils/stt/socket.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/socket.py)</small>

**`_LIVE_SOCKET_LEASES_LOCK`** = `threading.Lock()`


## class `STTSocket(ABC)`

### `send(self, data: bytes) -> bool`

`@abstractmethod`

Return whether this socket durably accepted the audio bytes.

### `finish(self) -> None`

`@abstractmethod`

### `finalize(self) -> None`

`@abstractmethod`

### `is_connection_dead(self) -> bool`

`@property` `@abstractmethod`

### `death_reason(self) -> Optional[str]`

`@property` `@abstractmethod`

## Functions

### `record_live_stt_socket_open(provider: str) -> None`

### `record_live_stt_socket_closed(provider: str) -> None`

### `track_live_stt_socket(socket: Any, provider: str) -> Any`

### `release_live_stt_socket(socket: Any) -> None`
