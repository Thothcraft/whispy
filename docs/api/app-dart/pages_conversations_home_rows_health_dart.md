# `home_rows_health.dart`

<small>`pages/conversations/home_rows_health.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/home_rows_health.dart)</small>

## class `HomeRowsHealth`

Reports the visible Home row count. The server keeps the daily peak.
Identical counts inside a minute are dropped so a rebuild storm does not post.
A failed report is dropped. It never invents a row count.

### `resetForTests()`

### `_post(int rowCount)`

### `_send(String root, int rowCount)`
