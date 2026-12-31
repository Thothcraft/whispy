# `device_live_sections.dart`

<small>`pages/settings/device/device_live_sections.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/device/device_live_sections.dart)</small>

## class `DeviceStatsRow extends StatelessWidget`

The device page's numbers: battery, how much Omi heard today, and audio still on the device —
or, while recordings are catching up, how much is still on its way. Every value is measured; a
stat with nothing to show is left out rather than invented.

### `build(BuildContext context)`

## class `_StatTile extends StatelessWidget`

### `build(BuildContext context)`

## class `DeviceRightNowGroup extends StatelessWidget`

Right now: the live episode this device is feeding. Offline audio catching up is the stat
row's Catching up tile, not a row here.

### `build(BuildContext context)`

## class `DeviceControlsGroup extends StatelessWidget`

Controls: pause and resume recording on this device.

### `build(BuildContext context)`
