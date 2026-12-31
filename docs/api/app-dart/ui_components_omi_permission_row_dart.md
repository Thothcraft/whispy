# `omi_permission_row.dart`

<small>`ui/components/omi_permission_row.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_permission_row.dart)</small>

## enum `OmiPermissionStatus`

Where one permission stands, as the reader can act on it (docs/ux-contract.md §15).

### `fromStatus(PermissionStatus status) => switch (status)`

Maps a `permission_handler` status. `denied` stays [askable] because both platforms prompt
again after a plain denial; they report `permanentlyDenied` once they stop prompting.

## class `OmiPermissionRow extends StatelessWidget`

One permission as a pre-prompt: what it is, why Omi wants it, and one action that fits its state.

* [OmiPermissionStatus.askable] → **Allow**, which runs [onAllow] (the caller fires the system
prompt there and then reports the new status).
* [OmiPermissionStatus.granted] → a check and "Allowed"; nothing to press.
* [OmiPermissionStatus.blocked] / [OmiPermissionStatus.serviceOff] → a line saying so and
**Open Settings** ([onOpenSettings], default `openAppSettings`).

The row never prompts by itself, and a screen's Continue never prompts either: only Allow does.
Onboarding and the Settings permission list use the same row so the copy and the recovery
path cannot drift.

```dart
OmiPermissionRow(
icon: Icons.notifications_none,
title: l10n.notifications,
reason: l10n.notificationsDesc,
status: _notifications,
onAllow: _requestNotifications,
)
```

### `_openSettings()`

### `build(BuildContext context)`
