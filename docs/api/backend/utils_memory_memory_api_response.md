# `utils.memory.memory_api_response`

<small>`utils/memory/memory_api_response.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/memory_api_response.py)</small>

HTTP response builders for public memory API payloads.

## Functions

### `memory_item_response(value: BaseModel | dict[str, Any], exposure: MemoryApiExposure, *, headers: Mapping[str, str] | None = None) -> JSONResponse`

### `memory_list_response(values: Iterable[BaseModel | dict[str, Any]], exposure: MemoryApiExposure, *, headers: Mapping[str, str] | None = None) -> JSONResponse`

### `memory_batch_response(values: Iterable[BaseModel | dict[str, Any]], exposure: MemoryApiExposure, *, created_count: int, headers: Mapping[str, str] | None = None) -> JSONResponse`
