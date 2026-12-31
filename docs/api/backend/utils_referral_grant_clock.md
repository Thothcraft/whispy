# `utils.referral_grant_clock`

<small>`utils/referral_grant_clock.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/referral_grant_clock.py)</small>

Promotional obligation accounting independent of billing delivery order.

Availability records time access was actually scheduled; gaps after an expired
schedule never consume the reward. Paid coverage is a union of intervals, not
an end watermark: a late earlier period can restore previously hidden time.

**`MAX_CLOCK_INTERVALS`** = `256`


## class `GrantClockCapacityError(ValueError)`

## Functions

### `merge_intervals(intervals: list[dict[str, int]]) -> list[dict[str, int]]`

### `extend_grant_clock(prior: Mapping[str, Any], grant: dict[str, Any], *, extension_start: int) -> dict[str, Any]`

### `requeue_for_paid_period(grant: Mapping[str, Any], subscription: Mapping[str, Any], *, now: datetime) -> dict[str, Any]`

## Internal functions

### `_accounting(grant: Mapping[str, Any]) -> dict[str, Any]`

### `_consumed_seconds(availability, coverage, epoch)`

### `_schedule(epoch, remaining, coverage)`
