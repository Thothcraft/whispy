# `thoth.settings.store`

<small>`thoth/settings/store.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/settings/store.py)</small>

Persistent node configuration (~/.thoth/config.json).

## class `ConfigStore`

JSON-backed node config: identity, pairing, local token, runtime.

### `__init__(self, path: Optional[Path] = None)`

### `save(self) -> None`

### `reload(self) -> None`

Re-read config.json — the daemon calls this on heartbeat ticks
so out-of-band writes (``thoth pair`` storing device_token) take
effect without a restart. A torn/failed read keeps the last good
state: replacing ``_data`` with {} would make the token/identity
getters regenerate and desync the running server.

### `get(self, key: str, default: Any = None) -> Any`

### `set(self, key: str, value: Any) -> None`

### `device_id(self) -> str`

`@property`

### `device_name(self) -> str`

`@property`

### `local_token(self) -> str`

`@property`

### `brain_url(self) -> str`

`@property`

### `device_token(self) -> Optional[str]`

`@property`

**Internal methods**

### `_load(self) -> Dict[str, Any]`

## Functions

### `config_dir() -> Path`

## Internal functions

### `_login_user() -> str`
