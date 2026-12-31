# `sync_cooldown_copy.dart`

<small>`pages/conversations/sync_cooldown_copy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/sync_cooldown_copy.dart)</small>

## Functions

### `syncCooldownTitle(RateLimitReason? reason, AppLocalizations l) => switch (reason)`

A cooldown always reads as a cooldown. Mapping any reason to the neutral
ready-count copy leaves a stalled sync looking like normal pending work,
which is how #10948 stayed invisible for a full day.
