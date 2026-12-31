# `fcm_token_registration.dart`

<small>`services/notifications/fcm_token_registration.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/notifications/fcm_token_registration.dart)</small>

## enum `PushRegistrationStage`

Closed vocabularies keep credentials, account IDs and SDK error text out of
the opt-in developer export. Diagnostics never gate registration.

## enum `PushRegistrationResult`

## class `FcmTokenRegistration`

One owner for token acquisition, accepted persistence and bounded retry.
SDK waits and old-account completions cannot block a replacement session.

### `_record(PushRegistrationStage stage, PushRegistrationResult result)`

### `_attempt(AuthSessionSnapshot owner, int epoch)`

### `_reset()`

### `dispose()`

## Functions

### `reserveFcmRegistrationOrder()`
