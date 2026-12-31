# `utils.mcp_api_keys`

<small>`utils/mcp_api_keys.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_api_keys.py)</small>

## Functions

### `generate_api_key() -> Tuple[str, str, str]`

Generates a new MCP API key.
Returns a tuple of (raw_key, hashed_key, key_prefix).

### `hash_api_key(api_key: str) -> str`

Hashes an API key using SHA256.
