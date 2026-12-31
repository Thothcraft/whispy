# `utils.api_key_families`

<small>`utils/api_key_families.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/api_key_families.py)</small>

Recognize Omi API key families so a key used on the wrong endpoint gets an actionable 401.

Each key family authenticates exactly one endpoint family: `omi_mcp_` keys only the MCP
endpoints, `omi_dev_` keys only the Developer API, and every other route requires a Firebase
ID token issued by the app. Presenting the wrong one otherwise fails as a generic
"Invalid authorization token" / "Invalid API Key", which reads as a broken key or a dead
endpoint rather than a key/endpoint mismatch.

**`MCP_KEY_PREFIX`** = `'omi_mcp_'`

**`DEV_KEY_PREFIX`** = `'omi_dev_'`

**`FIREBASE_FAMILY`** = `'firebase'`

**`MCP_FAMILY`** = `'mcp'`

**`DEV_FAMILY`** = `'dev'`

**`_FAMILY_BY_PREFIX`** = `{MCP_KEY_PREFIX: MCP_FAMILY, DEV_KEY_PREFIX: DEV_FAMILY}`

**`_KEY_USAGE`** = `{MCP_FAMILY: 'MCP API keys (omi_mcp_...) only authenticate the MCP endpoints under /v1/mcp/ (for example GET /v1/mcp/mem`

**`_ENDPOINT_EXPECTATION`** = `{FIREBASE_FAMILY: 'This endpoint requires a Firebase ID token from a signed-in Omi app', MCP_FAMILY: 'This endpoint requ`


## Functions

### `api_key_family(token: Optional[str]) -> str`

Family of the presented credential, inferred from its prefix.

### `wrong_key_family_detail(token: Optional[str], expected_family: str) -> Optional[str]`

401 detail explaining the mismatch, or None when the key belongs to `expected_family`.

### `malformed_api_key_detail(token: str, expected_family: str) -> Optional[str]`

Validate public key shape without consulting storage or echoing secrets.

### `unknown_api_key_detail(expected_family: str) -> str`
