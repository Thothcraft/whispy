# `utils.llm.gateway_byok`

<small>`utils/llm/gateway_byok.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/gateway_byok.py)</small>

BYOK credential envelope helpers for gateway-first routing.

**`_BYOK_GATEWAY_HEADER_PREFIX`** = `'X-Omi-Byok-'`

**`_BYOK_GATEWAY_HEADER_SUFFIX`** = `'-Key'`

**`_MAX_BYOK_GATEWAY_CLIENTS`** = `256`


## Functions

### `byok_gateway_header_name(provider: str) -> str`

### `byok_gateway_default_headers(provider: str, api_key: str) -> dict[str, str]`

### `get_or_create_omi_gateway_llm_for_byok(lane_id: str, *, provider: str, api_key: str, streaming: bool = False, options: Optional[Dict[str, Any]] = None, feature: str | None = None)`

Return a gateway-backed LangChain client that forwards the user's BYOK key.

## Internal functions

### `_remember_byok_client(cache_key: tuple[Any, ...], client: Any) -> None`
