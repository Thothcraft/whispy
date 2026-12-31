# `utils.plugin_transport`

<small>`utils/plugin_transport.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/plugin_transport.py)</small>

Opt-in, per-app authenticated transport for independently deployed plugins.

Legacy apps are unchanged. Configuration is server-only, never marketplace data.
See backend/docs/plugin-transport.md for the wire contract and rollout checklist.

**`ISSUER`** = `'omi-plugin-transport/v1'`


## class `PluginTransport`

Decorators: `dataclass(frozen=True)`

- **`app_id`** = `str`
- **`base_url`** = `str`
- **`key`** = `str`

### `validate_url(self, url: str) -> None`

### `health_url(self) -> str`

A non-mutating readiness probe on the trusted origin; deliveries stay signed.

### `token(self, uid: str, scope: str, *, ttl: int = 600, **claims) -> str`

### `decode(self, token: str, scope: str) -> dict`

### `setup_url(self, url: str, uid: str, scope: str = 'setup') -> str`

### `delivery_headers(self, uid: str, url: str, payload: dict) -> dict[str, str]`

## Functions

### `canonical_payload(payload: dict) -> bytes`

### `plugin_transport(app_id: str) -> PluginTransport | None`

An absent registration retains legacy behavior; a malformed one fails closed.

### `authorize_app_setup(app, uid: str)`

Decorate only this authenticated response; never modify cached app data.

### `strip_launch_credentials(app_id: str, integration: dict) -> None`

An owner editing app details must not persist a short-lived launch grant.
