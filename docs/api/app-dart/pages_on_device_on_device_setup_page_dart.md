# `on_device_setup_page.dart`

<small>`pages/on_device/on_device_setup_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/on_device/on_device_setup_page.dart)</small>

## class `OnDeviceSetupPage extends StatefulWidget`

Step 1 of 2: get the speech model. Recording never waits on this, so Next is always available
and the download carries on in the background. Not used for an OS-managed speech engine.

## class `_OnDeviceSetupPageState extends State<OnDeviceSetupPage>`

### `_next()`

### `build(BuildContext context)`

## class `OnDeviceModelCard extends StatelessWidget`

The speech model's size, state and the one action that state offers (Download, Cancel or Try
Again).

### `build(BuildContext context)`

### `_action(BuildContext context, OnDeviceModelStatus status)`

## Functions

### `onDeviceOpensDownloadSetup(OnDeviceModel model)`

Parakeet setup opens only after a positive non-OS-managed engine. A null or failed
detection stays unavailable; Android Whisper is that positive download engine.
