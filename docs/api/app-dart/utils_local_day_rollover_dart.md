# `local_day_rollover.dart`

<small>`utils/local_day_rollover.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/local_day_rollover.dart)</small>

## class `LocalDayRollover`

Rechecks the civil clock at midnight and at most once a minute while open.
The short check also catches timezone/clock changes without a lifecycle event.

### `LocalDayRollover(this.onChanged)`

### `_schedule()`
