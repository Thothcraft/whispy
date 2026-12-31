# `firmware_update.dart`

<small>`pages/home/firmware_update.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/firmware_update.dart)</small>

## class `FirmwareUpdate extends StatefulWidget`

## class `_FirmwareUpdateState extends State<FirmwareUpdate> with FirmwareMixin`

### `_answered(Future<bool> Function() lookup)`

Asks the server which firmware is current. A check that got no answer shows an error state
with Try Again, never "Your device is up to date" (ux-contract §17.2).
A lookup that throws (a malformed answer) is a failed check, never an endless spinner (D1).

### `_check()`

### `setState(()`

### `_failCheck()`

### `initState()`

### `didChangeDependencies()`

### `dispose()`

### `_warningCard(String text)`

"Do not close the app…" — shown before the update starts (in the pre-flight sheet) and while
it runs.

### `_buildProgressSection()`

### `_buildSuccessSection()`

### `_buildFailedSection(FirmwareUpdateFailure failure)`

A failed update says why, whether the device is safe, and what to do next (onboarding-home #16).

### `_startUpdate()`

Starts the update after the pre-flight: battery enforced in code (not a checklist item), the
risky-version warning, then the checklist sheet with the "don't close the app" warning.

### `_batteryWarning()`

### `_buildUpdateSection()`

### `_buildLoadingSection()`

### `build(BuildContext context)`
