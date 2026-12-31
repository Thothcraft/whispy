# `models.connector_access`

<small>`models/connector_access.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/connector_access.py)</small>

Wire contract for connector scope requirements and minting defaults.

## class `ConnectorAccess(BaseModel)`

- **`client_ids`** = `list[str]`
- **`required_scopes`** = `list[str]`
- **`default_scopes`** = `list[str]`

## Functions

### `connector_access(connector: str) -> ConnectorAccess`
