# `page.dart`

<small>`pages/onboarding/find_device/page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/find_device/page.dart)</small>

## class `FindDevicesPage extends StatefulWidget`

## class `_FindDevicesPageState extends State<FindDevicesPage>`

### `initState()`

### `dispose()`

### `_scanDevices()`

A missing Bluetooth (or, on Android 11 and older, location) permission goes through the one
global recovery prompt, [BluetoothGuidanceListener]: "Permissions required" with Open
Settings. This page never draws its own Bluetooth dialog (onboarding-home #12).

### `publishGuidance()`

### `_scanAgain()`

### `setState(()`

### `_showConnectionGuide()`

### `build(BuildContext context)`
