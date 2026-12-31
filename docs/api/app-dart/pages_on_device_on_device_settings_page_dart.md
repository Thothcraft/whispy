# `on_device_settings_page.dart`

<small>`pages/on_device/on_device_settings_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/on_device/on_device_settings_page.dart)</small>

## class `OnDeviceSettingsPage extends StatefulWidget`

Settings › Transcription › On-Device Transcription, reading the app's providers.

## class `_OnDeviceSettingsPageState extends State<OnDeviceSettingsPage>`

### `didChangeDependencies()`

### `_load()`

### `setState(()`

### `build(BuildContext context)`

## class `OnDeviceSettingsView extends StatelessWidget`

### `build(BuildContext context)`

### `unawaited(()`

### `_confirmRemove(BuildContext context, OnDeviceTranscriptionController controller)`

## class `OnDeviceSettingsEntry extends StatefulWidget`

The row on the Transcription settings page that opens [OnDeviceSettingsPage]. Nothing while the
on-device flag is off.

## class `_OnDeviceSettingsEntryState extends State<OnDeviceSettingsEntry>`

### `initState()`

### `build(BuildContext context)`

## Functions

### `onDeviceUsageResetsOn(DateTime now)`

Shared usage resets on the 1st of the next UTC month when the backend date is unknown.
Returned as a calendar date (local midnight) so it displays as the 1st in every time zone.
