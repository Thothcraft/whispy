# `on_device_queue_banner.dart`

<small>`pages/on_device/on_device_queue_banner.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/on_device/on_device_queue_banner.dart)</small>

## class `OnDeviceQueueBanner extends StatefulWidget`

The conversations list's banner for recordings waiting on this phone. Renders nothing unless the
on-device flag is on and something is waiting.

## class `_OnDeviceQueueBannerState extends State<OnDeviceQueueBanner>`

### `initState()`

### `didChangeDependencies()`

### `_loadUsage()`

### `setState(()`

### `build(BuildContext context)`

## class `OnDeviceQueueBannerView extends StatelessWidget`

The banner's content for a given state; [OnDeviceQueueBanner] supplies the inputs.

- Model ready and on-device on: "3h 20m waiting to transcribe", why it is waiting, Transcribe Now.
- No model yet (on, or the usage limit is reached): finish setup, with the download size.
- OS-managed speech assets still installing: progress only.
- This phone cannot run the model and the limit is reached: audio stays saved; open plans.

### `build(BuildContext context)`

### `_waiting(BuildContext context, OnDeviceSettings settings)`

### `_finishSetup(BuildContext context, OnDeviceModelStatus status)`

### `_engineUnavailable(BuildContext context)`

### `_unsupported(BuildContext context)`

## class `_OsAssetProgress extends StatefulWidget`

Progress only, while iOS installs speech assets. No explanation.

## class `_OsAssetProgressState extends State<_OsAssetProgress>`

### `initState()`

### `build(BuildContext context)`

## class `OnDeviceChargerWaitLine extends StatelessWidget`

Offline Sync's quiet status line while on-device recordings wait for a charger; renders nothing
otherwise. Recording rows do not name the charger wait.

### `build(BuildContext context)`

## Functions

### `openOnDeviceUsagePlans(BuildContext context)`

Opens that sheet from the settings "Get more usage" row.

Returns false when the sheet is unavailable. This row does not open the legacy usage page.

### `loadOnDeviceUsage(String locale)`

The storefront `usage` object. Null when the sheet is off or the payload is not the shared
budget. The client never invents hours from a local counter.

### `onDevicePlansSheetAvailable(BuildContext context)`
