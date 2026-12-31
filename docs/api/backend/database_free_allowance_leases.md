# `database.free_allowance_leases`

<small>`database/free_allowance_leases.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/free_allowance_leases.py)</small>

Shared shadow reservations against the authoritative monthly billing snapshot.

No provider permission is granted here. Expired, unaccounted work retains its
hold until billing settles it: a worker crash must never manufacture credit.
All mutation retries contain Firestore reads/writes only, under erasure fences.

**`LEASE_SECONDS`** = `30`

**`MAX_OPEN_LEASES`** = `128`

**`BILLING_SOURCES`** = `frozenset({'live', 'upload', 'batch', 'one_shot', 'ptt', 'unknown'})`


## class `Reference`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`month`** = `str`
- **`key`** = `str`

## class `Lease(Reference)`

Decorators: `dataclass(frozen=True)`

- **`seconds`** = `float`
- **`expires_at`** = `float`

## class `Decision`

Decorators: `dataclass(frozen=True)`

- **`reason`** = `str`
- **`remaining`** = `float`
- **`lease`** = `Lease | None`

## Functions

### `reference(uid: str, operation: str, now: datetime, *, billing_period: str | None = None) -> Reference`

Server operation identity, distinct from permission to spend.

### `reserve(uid: str, operation: str, seconds: float, limit: float, *, now: datetime | None = None, partial: bool = False, elapsed_seconds: float = 0, billing_period: str | None = None, firestore_client: Any = None) -> Decision`

Atomically reserve once across replicas; retries cannot duplicate a hold.

A live caller may request the final partial window. Same-operation renewal
cannot resurrect an expired or settled lease. No cohort or flag is read.

### `chargeable_seconds(uid: str, now: datetime, *, firestore_client: Any = None) -> float`

Summary/memory and speech observe the identical billing + holds ledger.

### `prepare_settlement(transaction: Any, user: Any, leases: Sequence[Reference], billed_seconds: float, *, now: datetime, daily_ptt: bool = False, allow_unreserved: bool = False, source: str = 'unknown', decision: str = 'unobserved') -> Callable[[], bool]`

Read BEFORE billing writes; queue release in the SAME billing transaction.

Called only by trusted usage writers holding their publication fence. The
exact writer's billed units are stored in receipts; input duration estimates
never become billed seconds. Unrelated usage cannot release these holds.
PTT currently bills a separate daily counter; its shadow consumption is
retained here without modifying monthly billing or the existing daily cap.

### `settle_billed(leases: Sequence[Reference], seconds: float, *, now: datetime | None = None, daily_ptt: bool = False, registered_only: bool = False, source: str = 'unknown', decision: str = 'unobserved', batch_content_id: str | None = None, batch_billing_started_at: datetime | None = None, firestore_client: Any = None) -> bool`

Release ONLY after the trusted usage writer confirms its billing commit.

This watch-only adapter deliberately follows billing in a separate fenced
transaction. A lost reply retains excess holds (conservative); it cannot
release credit before billing or roll back served usage on telemetry error.
Unadmitted watch-only spend is still recorded once in the receipt.

### `settle_daily_ptt(lease: Reference, seconds: float, *, now: datetime | None = None, firestore_client: Any = None) -> bool`

Idempotently mirror successful daily PTT settlement, never monthly billing.

## Internal functions

### `_number(value: Any) -> float`

### `_period(now: datetime) -> tuple[str, float]`

### `_ref(user: Any, month: str) -> Any`

### `_receipt(user: Any, month: str, key: str) -> Any`

### `_operation(user: Any, key: str) -> Any`

### `_operation_months(data: Any) -> list[str]`

### `_state(data: Any) -> dict`

### `_held(state: dict) -> float`

### `_batch_aggregate(transaction: Any, user: Any, content_id: str, expected_start: datetime | None, now: datetime, refused: bool, client: Any)`

One monotonic receipt per committed content-billing generation.

Unit receipts carry zero; an absent/previously settled chunk cannot own or
lose the aggregate. Read the writer's actual integer billing counter, never
a request estimate or a caller's stale partial delta.
