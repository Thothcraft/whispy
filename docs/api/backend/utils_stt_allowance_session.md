# `utils.stt.allowance_session`

<small>`utils/stt/allowance_session.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/allowance_session.py)</small>

Watch-only operation scopes joining provider reservations to billing units.

An operation owns one hold across retries, channels, and provider replacements.
Refusals are evidence only: this module never returns serving permission and
never suppresses audio. Renewal uses the billing clock, not packet counts.

## class `Operation`

### `__init__(self, uid: str, path: str, *, operation: str | None = None, seconds: float | None = None, live = False, billing_period: str | None = None)`

### `reserve(self, provider, *, customer_funded = False) -> None`

### `async reserve_async(self, provider, *, customer_funded = False, timeout = 2.5) -> None`

### `billed(self, seconds: float, *, daily_ptt = False) -> None`

### `renew_delay(self) -> float`

### `async monitor(self) -> None`

**Internal methods**

### `_locked_reserve(self, provider, *, customer_funded = False) -> None`

### `_reserve(self, provider, *, customer_funded = False) -> None`

### `_locked_billed(self, seconds: float, *, daily_ptt = False) -> None`

### `_billed(self, seconds: float, *, daily_ptt = False) -> None`

## Functions

### `async track(scope: Operation, *, close: bool = False)`

`@asynccontextmanager`

Own a renewal task and its context through a complete provider operation.

### `operation(path: str, *, live = False)`

Bind an authenticated entrypoint; child tasks inherit this billing unit.
