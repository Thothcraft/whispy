# `utils.home_rows_metric`

<small>`utils/home_rows_metric.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/home_rows_metric.py)</small>

Pod-local daily peak of visible Home rows.

``uid`` is an in-memory key and is never a Prometheus label. A later report
on the same UTC day raises the stored peak and adds only the delta, so
``sum / count`` is the average of each user's best settled Home that day.
A user who hits two pods is counted twice. Fail-open.

**`MAX_ROWS`** = `500`

**`MAX_KEYS`** = `50000`

**`OMI_HOME_ROWS_USER_DAY_SUM`** = `Counter('omi_home_rows_user_day_sum_total', 'Sum of per-user daily peak visible Home row counts. Never labeled by uid.')`

**`OMI_HOME_ROWS_USER_DAY_COUNT`** = `Counter('omi_home_rows_user_day_count_total', 'User-days that reported a Home row count. Never labeled by uid.')`


## Functions

### `reset_home_rows_for_tests() -> None`

### `observe_home_rows(uid: str, row_count: object) -> bool`

Record one Home snapshot. Returns whether it changed the daily peak.
