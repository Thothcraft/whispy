# `utils.observability.owner_identity_retry`

<small>`utils/observability/owner_identity_retry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/owner_identity_retry.py)</small>

Bounded candidate funnel, independent of identity and finalization outcomes.

**`PASSES`** = `frozenset({'first', 'late'})`

**`FUNNEL_REASONS`** = `{'entry': frozenset({'candidate'}), 'eligible': frozenset({'candidate'}), 'deferred': frozenset({'slot_limit', 'coalesce`

**`PAIRS`** = `frozenset(((stage, reason) for stage, reasons in FUNNEL_REASONS.items() for reason in reasons))`

**`OWNER_IDENTITY_RETRY`** = `_counter()`


## class `ResolverTrace`

Decorators: `dataclass`

- **`pass_name`** = `str`
- **`reason`** = `str`

## Functions

### `record_retry(pass_name: str, stage: str, reason: str, count: int = 1) -> None`

Telemetry failure and unknown labels cannot change a product outcome.

### `identity_pass(pass_name: Optional[str]) -> Iterator[None]`

`@contextmanager`

Invocation-local diagnostics only; neither model fields nor stored payloads.

### `resolver_trace() -> Optional[ResolverTrace]`

### `resolver_reason(reason: str) -> None`

## Internal functions

### `_counter() -> Counter`
