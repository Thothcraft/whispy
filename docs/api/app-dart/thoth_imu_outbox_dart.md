# `imu_outbox.dart`

<small>`thoth/imu_outbox.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/imu_outbox.dart)</small>

## class `ImuOutbox`

A bounded, single-flight queue for captured windows. The head is retained
until the receiver confirms it. IDs and capture times survive retries.

### `enqueue(Map<String, dynamic> observation)`

### `_drain()`

### `clear()`

Explicit detach: abandon this session's windows rather than send them
to a different device/account. A completed request cannot be recalled.
