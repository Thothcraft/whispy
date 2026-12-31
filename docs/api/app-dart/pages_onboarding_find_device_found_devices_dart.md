# `found_devices.dart`

<small>`pages/onboarding/find_device/found_devices.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/find_device/found_devices.dart)</small>

## class `FoundDevices extends StatefulWidget`

## class `_FoundDevicesState extends State<FoundDevices> with WidgetsBindingObserver`

### `initState()`

### `dispose()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `unawaited(()`

### `_handleRayBanMetaOnboarding(BtDevice device, OnboardingProvider provider)`

### `_handleAppleWatchOnboarding(BtDevice device, OnboardingProvider provider)`

### `_showWatchNotReachableBottomSheet(String deviceId)`

Show bottom sheet when Apple Watch is not reachable

### `_showMicrophonePermissionPage(AppleWatchDeviceConnection connection)`

### `_completeAppleWatchOnboarding(BtDevice device, OnboardingProvider provider)`

### `_showFirmwareWarningIfNeeded(BtDevice device)`

### `_showOffline(BtDevice device)`

### `_showRoomNode(BtDevice device)`

Room nodes (Room1) are presence-detected over BLE but pair through
WiFi/Brain — tapping shows info instead of starting BLE pairing.

### `build(BuildContext context)`

### `_devicesList(OnboardingProvider provider)`
