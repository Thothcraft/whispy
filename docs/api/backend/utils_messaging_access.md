# `utils.messaging.access`

<small>`utils/messaging/access.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/access.py)</small>

Fail-closed channel admission using the existing subscription authority.

## class `AccessDenied(PermissionError)`

### `__init__(self, reason, message)`

## class `SeatFull(AccessDenied)`

### `__init__(self)`

## Functions

### `remote_enabled(channel)`

Optional content-free operator switch; failures deny, cache lifetime <=60s.

### `require_access(uid, channel = 'telegram')`

### `require_app_access(uid)`

App awareness is enabled when at least one channel admits this user.
