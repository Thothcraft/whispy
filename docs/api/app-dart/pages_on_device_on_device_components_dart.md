# `on_device_components.dart`

<small>`pages/on_device/on_device_components.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/on_device/on_device_components.dart)</small>

## class `OnDeviceChoiceCard extends StatelessWidget`

A selectable option card: a title with an optional badge or trailing note, a description, an
optional meta line, and a selection mark. The whole card is one radio-style target.

### `build(BuildContext context)`

## class `OnDeviceBadge extends StatelessWidget`

A small filled pill on the accent: "Included", "Recommended".

### `build(BuildContext context)`

## class `OnDeviceStatusChip extends StatelessWidget`

A non-interactive status pill with a glyph: "Waiting for charger", "Transcribed on this iPhone".

### `build(BuildContext context)`

## class `OnDeviceFactRow extends StatelessWidget`

A line with a leading glyph, for short reassurances under a setup step.

### `build(BuildContext context)`

## class `OnDeviceStepLabel extends StatelessWidget`

The step label above a setup heading ("Step 1 of 2").

### `build(BuildContext context)`

## class `OnDeviceProgressBar extends StatelessWidget`

A thin determinate bar, the same as the usage meters.

### `build(BuildContext context)`

## Functions

### `onDeviceMeterLine(StorefrontUsage usage)`

The plans sheet and this meter share the storefront catalog. The backend string is the
only copy; the device locale is sent on the request that produced [usage].
