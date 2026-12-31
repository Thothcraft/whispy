# `utils.stt.allowance_watch`

<small>`utils/stt/allowance_watch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/allowance_watch.py)</small>

Watch-only spend-point evidence for the free-allowance reservation rollout.

This deliberately cannot refuse a provider call. The existing admission policy
continues to serve until the one-day reconciliation gate has passed.

**`PATHS`** = `frozenset({'live_open', 'live_billing', 'prerecorded', 'batch_gpu', 'batch_provider', 'one_shot', 'ptt', 'processing', '`

**`PROVIDERS`** = `frozenset({'deepgram', 'soniox', 'modulate', 'parakeet', 'llm'})`


## class `Snapshot`

Decorators: `dataclass(frozen=True)`

- **`decision`** = `str`
- **`remaining`** = `float | None`

## Functions

### `enabled() -> bool`

### `entitlement(uid: str | None, *, customer_funded: bool = False) -> tuple[str, float | None]`

Free-only billing entitlement, with no launch-date/cohort/rollout gate.

### `snapshot(uid: str | None, *, customer_funded: bool = False, now: datetime | None = None) -> Snapshot`

Speech and processing observe identical billed seconds plus in-flight holds.

### `emit(path: str, provider: Any, decision: str, seconds: float) -> None`

### `observe(uid: str | None, path: str, provider: Any, seconds: float = 0, *, customer_funded: bool = False) -> None`

Emit bounded aggregate evidence; no exception or result can affect serving.

The kill switch disables instrumentation, not any existing admission check.
Requested seconds and billed seconds must never be summed together.

### `observe_unbound(uid: str | None, path: str, provider: Any, seconds: float = 0, *, customer_funded = False) -> None`

A new/unwired spend path cannot turn a snapshot into reservation permission.

### `observe_request(path: str, provider: str, seconds: float = 0) -> None`

For synchronous provider clients; authentication context crosses executors.

### `async observe_async(uid: str | None, path: str, provider: Any, seconds: float = 0, *, customer_funded: bool = False, timeout: float = 2.5) -> None`

## Internal functions

### `_policy()`

### `_monthly_seconds(uid: str, now: datetime, *, firestore_client: Any = None) -> float`

Read the billing ledger directly, without launch-date or cohort fallbacks.

A projection without a verified baseline is unavailable, not zero. This
reader never scans account data, rebuilds a projection, or creates a user.
