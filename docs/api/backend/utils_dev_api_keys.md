# `utils.dev_api_keys`

<small>`utils/dev_api_keys.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dev_api_keys.py)</small>

## Functions

### `generate_dev_api_key() -> Tuple[str, str, str]`

Generates a new Developer API key.
Returns a tuple of (raw_key, hashed_key, key_prefix).

### `hash_dev_api_key(api_key: str) -> str`

Hashes an API key using SHA256.
