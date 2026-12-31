# `utils.translation_demand`

<small>`utils/translation_demand.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation_demand.py)</small>

Socket-local transcript visibility admission with monotonic receipt time.

## class `DemandPolicy(str, Enum)`

- **`legacy_unknown`** = `'legacy_unknown'`
- **`legacy_stale`** = `'legacy_stale'`
- **`viewed`** = `'viewed'`
- **`hidden`** = `'hidden'`
- **`lease_expired`** = `'lease_expired'`
- **`closed`** = `'closed'`

## class `DemandSnapshot`

Decorators: `dataclass(frozen=True)`

- **`policy`** = `DemandPolicy`
- **`expires_at`** = `float | None`
- **`generation`** = `int`

## class `TranslationDemand`

A report belongs only to the authenticated socket that owns this object.

### `__init__(self, clock: Callable[[], float] = time.monotonic, lease_seconds: float = 60) -> None`

### `observe(self, payload: Mapping[str, object]) -> bool`

### `snapshot(self) -> DemandSnapshot`

### `close(self) -> None`
