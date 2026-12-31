# `sync_error_card.dart`

<small>`pages/conversations/widgets/sync_error_card.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/sync_error_card.dart)</small>

## class `SyncErrorCard extends StatelessWidget`

Red banner shown on the sync page when a sync fails. The message must
reflow in full: it carries the recovery instruction (e.g. "press the
Pendant's button to stop recording, then sync again"), so it is never
clamped or ellipsized — a truncated error hides exactly what the user
needs to do, and truncation is worse at large accessibility text scales.

### `build(BuildContext context)`
