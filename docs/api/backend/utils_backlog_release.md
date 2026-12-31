# `utils.backlog_release`

<small>`utils/backlog_release.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/backlog_release.py)</small>

May this automatic release take its next recording now, and at what priority?

Manual choices never come here. A trial's first ``PRIORITY_HOURS`` run at normal backfill
priority; everything else waits for idle GPUs at DEEP. Both spend the owner's daily limit
and the fleet budgets. Every failure answers no: the audio stays held and the next sweep asks again.

**`SOURCES`** = `('trial', 'conversion')`


## class `Decision`

Decorators: `dataclass(frozen=True)`

- **`allowed`** = `bool`
- **`reason`** = `str`
- **`normal_priority`** = `bool`
- **`updates`** = `dict`

## class `IdleGate`

Counts the HPA's own ready units. No sample, or a stale one, reads as not idle.

### `__init__(self, count: Callable[[int, float], int], *, clock: Callable[[], float] = time.time) -> None`

### `idle(self) -> bool`

## Functions

### `idle() -> bool`

### `batch_serves(uid: str) -> bool`

Held audio reaches the batch GPUs only once legacy sync is off for this owner.

While legacy serves the owner, a hold recovers on the live Parakeet pool or a
vendor, which the idle gate cannot see, so an automatic release waits instead.

### `decide(uid: str, job: dict[str, Any], units: float, *, kind: str = 'audio', now: float | None = None, batch_serving: Callable[[str], bool] = batch_serves, idle_now: Callable[[], bool] = idle, reserve_fleet: Callable[[float], bool] = _reserve_fleet) -> Decision`

The checks run cheapest first, and the fleet budget last so a refusal spends nothing.

A deferred summary (``kind='text'``) uses no GPU: it skips the route and idle checks but
still spends the owner's day and the fleet budget.

## Internal functions

### `_reserve_fleet(seconds: float) -> bool`
