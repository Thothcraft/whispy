# `utils.external_oauth.scopes`

<small>`utils/external_oauth/scopes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_oauth/scopes.py)</small>

Exact capability-to-provider-scope registry and canonicalization.

**`SCOPE_REGISTRY_REVISION`** = `'google-read-v1'`

**`OPENID`** = `'openid'`

**`EMAIL`** = `'email'`

**`CALENDAR_EVENTS_READONLY`** = `'https://www.googleapis.com/auth/calendar.events.readonly'`

**`GMAIL_READONLY`** = `'https://www.googleapis.com/auth/gmail.readonly'`


## class `GrantFamily`

Decorators: `dataclass(frozen=True)`

- **`connector`** = `Connector`
- **`client_alias`** = `str`
- **`grant_family`** = `str`
- **`capability`** = `Capability`
- **`scopes`** = `frozenset[str]`

## Functions

### `canonicalize_scopes(scopes: Iterable[str]) -> frozenset[str]`

### `require_exact_scopes(connector: Connector, scopes: Iterable[str]) -> frozenset[str]`

### `scope_digest(scopes: Iterable[str]) -> str`
