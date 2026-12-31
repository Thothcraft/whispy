# `onboarding_provider.dart`

<small>`providers/onboarding_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/onboarding_provider.dart)</small>

## class `OnboardingProvider extends BaseProvider with MessageNotifierMixin implements IDeviceServiceSubsciption`

### `dismissPairingFailure()`

### `recheckPermissionBlock()`

Back in the app (from Settings or anywhere else) while a Bluetooth permission block shows:
reads the permission again without prompting. True when it is now granted, so the page can
search again by itself.

### `OnboardingProvider()`

### `_syncSavedDevices()`

### `updatePermissions()`

### `setLoading(bool value)`

### `updateBluetoothPermission(bool value)`

### `updateLocationPermission(bool value)`

### `updateNotificationPermission(bool value)`

### `updateBackgroundPermission(bool value)`

### `updateMicrophonePermission(bool value)`

### `askForBluetoothPermissions()`

### `readBluetoothPermission()`

Whether Omi may scan for and connect to Bluetooth devices, read without prompting.

### `startQuietDeviceScan()`

Starts looking for nearby devices in the background, without prompts, when Bluetooth is
already allowed. "Connect your Omi" then shows the device the moment it opens.

### `endSearch()`

Ends a search screen's session: stops scanning and clears "nothing found", so the next search
screen (onboarding's Connect Omi or the in-app pairing page, which share this provider) starts
fresh instead of opening on a stale "No Omi Found".

### `askForNotificationPermissions()`

### `askForBackgroundPermissions()`

### `alwaysAllowLocation()`

### `askForMicrophonePermissions()`

### `setDeviceProvider(DeviceProvider provider)`

### `deviceAlreadyUnpaired()`

### `_getConnectedDevice(String deviceId)`

### `_ensureOsFacts()`

### `_onNativeScanBlocked(String reason)`

### `_pairingBlockForAdapter(BluetoothAdapterState state)`

### `cancelActiveScan()`

### `dispose()`

### `onDeviceConnectionStateChanged(String deviceId, DeviceConnectionState state)`

### `onDevices(List<BtDevice> devices)`

### `onStatusChanged(DeviceServiceStatus status)`
