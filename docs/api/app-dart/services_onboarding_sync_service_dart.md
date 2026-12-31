# `onboarding_sync_service.dart`

<small>`services/onboarding_sync_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/onboarding_sync_service.dart)</small>

## class `OnboardingSyncService`

A bounded, account-owned outbox for the three onboarding state fields.
Local writes and acknowledgements serialize; network I/O never holds that lock.

### `pending(String owner)`

### `bindSession(AuthSessionSnapshot? session)`

### `setActive(bool active)`

### `flush()`

### `_drain()`

### `_serialize(()`

### `dispose()`
