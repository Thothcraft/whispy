# `utils.batch_pipeline.projection_drain`

<small>`utils/batch_pipeline/projection_drain.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_drain.py)</small>

Continuous, fair per-owner projection drains inside one serving process.

The sweep only discovers owners whose chain head it could advance. Each owner
then drains here, in chain order, without sharing a per-sweep walk budget with
every other owner. The result log stays the durable outbox: a drain task is only
a wakeup, and restart, failure or rollback leaves the same pending rows for the
next sweep. Ordering is still the assignment transaction's predecessor fence;
the advisory owner claim, held per step, keeps one walker per owner.

**`MAX_OWNER_DRAINS`** = `max_owner_drains()`

**`DRAIN_TURN_SECONDS`** = `120.0`

**`FIRST_TURN_SECONDS`** = `float(owner_drain_first_turn_seconds())`

**`BACKLOG_OWED_TURNS`** = `4`

**`DRAIN_STEP_SECONDS`** = `15.0`

**`MAX_DELAYED_OWNERS`** = `1024`


## class `OwnerDrains`

### `__init__(self, projector: Projector)`

### `request(self, owners) -> None`

### `classes(self) -> bool`

### `next_owner(self) -> str | None`

Newly requested owners first. With no backlog owner running, one goes ahead after
BACKLOG_OWED_TURNS rounds of new owners, so the backlog advances however many arrive.

### `should_yield(self, owner: str) -> bool`

A backlog turn ends at this step when newly requested owners wait with no free
slot: one backlog turn per waiting owner, and never the last one running.

### `launch(self) -> None`

### `async observed_admission(self, owner: str, *, continuation: bool = False) -> bool`

### `async blocking(self, fn, *args, **kwargs)`

### `claim_check(namespace, key)`

`@staticmethod`

### `async admit_and_run(self, owner: str, *, continuation: bool = False) -> bool`

### `privacy_head_unchanged(self, owner: str) -> tuple[bool, bool]`

One cheap result read; missing version or read failure releases the wake.

### `defer(self, owner: str, *, delay: float | None = None, wake: bool = True) -> bool`

Hold ``owner`` out of admission for ``delay`` seconds.

``wake=True`` re-requests the owner when the hold expires. ``wake=False``
only releases the hold: the owner waits for its next ordinary request
(the sweep), so the hold can never make retries more frequent.

### `close(self) -> None`

### `finished(self, owner: str, task: asyncio.Task) -> None`

### `defer_live_target(self, owner: str) -> bool`

### `async run(self, owner: str, *, turn_seconds: float = DRAIN_TURN_SECONDS) -> bool`

One turn; True when the chain had more rows when the turn ended.

## Functions

### `set_recurring_sweep(mode: str | None) -> None`

### `recurring_sweep_active() -> bool`

### `is_privacy_stop(stop: str | None) -> bool`

Zero-progress privacy stops the drain backs off: a ProjectionBlocked privacy
disposition ('blocked_privacy_*') or a BatchPrivacyBlocked fence ('privacy_blocked',
e.g. after the #24747 refusal fall-through re-fences assignment).
