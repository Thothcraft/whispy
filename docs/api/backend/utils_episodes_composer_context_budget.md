# `utils.episodes.composer_context_budget`

<small>`utils/episodes/composer_context_budget.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/composer_context_budget.py)</small>

One context deadline, including provider retries and non-cooperative SDKs.

## Functions

### `bounded_gather(load: Callable[[float], tuple[str, str]], fallback_profile: str) -> tuple[str, str]`

Bound the caller even if an SDK ignores its remaining-time RPC timeout.

The existing optional-context executor has four workers and no queue. Slots
stay owned until those workers exit; busy callers fail empty immediately.
Providers share the absolute deadline and check it before further IO.
Late results are discarded, never cached or published to another compose.

## Internal functions

### `_fallback(reason: str) -> None`

### `_submit(worker: Callable[[], None]) -> None`
