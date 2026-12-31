# `upgrade_alert.dart`

<small>`widgets/upgrade_alert.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/upgrade_alert.dart)</small>

## class `MyUpgrader extends Upgrader`

## class `MyUpgradeAlert extends UpgradeAlert`

## class `MyUpgradeAlertState extends UpgradeAlertState`

## class `UpdatePrompt extends StatelessWidget`

The update sheet's content, in Omi's own words rather than the `upgrader` package's ("…is now
available-you have…"), in every locale: the app icon, the title and message, a short What's New
from the store's release notes when there are any, then Update and Not Now. A version that is
no longer supported gets "Update required" and no Not Now.

### `build(BuildContext context)`

## class `_OmiAppIcon extends StatelessWidget`

Omi's app icon: the eight dots in black on a white tile, and in dark mode the way iOS draws a
dark icon, white dots on a dark tile, so it doesn't glare out of the sheet.

### `build(BuildContext context)`

## class `UpdateWhatsNew extends StatelessWidget`

"What's New" in the update sheet: the first two lines of the store's release notes, one bullet
each, in a quiet box.

### `fromReleaseNotes(String? releaseNotes)`

The first two non-empty lines of [releaseNotes], list markers dropped; null when there is
nothing to show.

### `build(BuildContext context)`
