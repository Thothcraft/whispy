# `read_retry.dart`

<small>`backend/http/read_retry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/read_retry.dart)</small>

## class `ReadRetry`

Endpoint-owned retries. Pool retries stay disabled so they cannot bypass
Retry-After. Auth replay remains owned by shared.dart.

### `close()`

Cancel real backoff timers and wake any waiting request without replaying.

### `_pause(Duration delay)`
