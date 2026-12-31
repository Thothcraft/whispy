# `account_deletion.dart`

<small>`backend/http/api/account_deletion.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/account_deletion.dart)</small>

## class `AccountDeletionStatus`

Additive owner-facing contract. Missing policy fields never imply a grace window.

### `graceDaysAt(DateTime now)`

Round down: never promise more time than the authoritative deadline allows.

## class `AccountDeletionApi`

## Functions

### `_object(String body)`
