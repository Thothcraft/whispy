# `utils.external_read_contract`

<small>`utils/external_read_contract.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_read_contract.py)</small>

Additive contracts for the array-shaped Developer API read endpoints.

## Functions

### `reject_unknown_query(request: Any, allowed: Iterable[str]) -> None`

### `ignore_unknown_query(request: Any, allowed: Iterable[str], response: Any = None) -> None`

Released list/detail routes ignored unknown query parameters before the explicit
read contract; live third-party clients still send extra filters (for example
``include_discarded``, ``statuses`` or ``order``), so these routes keep ignoring them.
The count is reported in ``X-Omi-Ignored-Query-Params`` so callers can notice.

### `utc_window(start: Optional[datetime], end: Optional[datetime]) -> tuple`

### `pagination_headers(response: Any, *, limit: int, has_more: bool, next_offset: Optional[int] = None, next_cursor: Optional[str] = None) -> None`

## Internal functions

### `_is_cache_buster_parameter(name: str) -> bool`

Keep common inert cache-buster query keys compatible with older callers.
