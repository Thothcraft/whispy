# `database.episode_recorded_components`

<small>`database/episode_recorded_components.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/episode_recorded_components.py)</small>

Canonical partition of newly recorded historical components.

All facts are recorded intervals, persisted alongside the episode metadata.
Repartitioning a new historical component when an earlier prefix arrives makes
its four-hour cuts independent of delivery order. Existing live/user/calendar
boundaries are immutable fences and keep the established attachment path.

**`ADMISSION_CLOSED`** = `'closed'`


## Functions

### `partition(uid, facts)`

Pure canonical components and half-open cap windows, in recorded order.

### `attach(uid, cid, source, start, end, *, candidates, template, choose, firestore_client, page_limit, transaction = None, fence_row = None, pending_at = None, deadline_floor = None, detach_from = None, admission = False) -> dict[str, Any] | str | None`

One fenced transaction, or None when an established boundary owns intake.

## Internal functions

### `_automatic(row)`

### `_connected(row, start, end)`

### `_state(template, window, previous, facts)`
