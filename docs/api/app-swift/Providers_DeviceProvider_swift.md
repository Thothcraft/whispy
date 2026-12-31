# `DeviceProvider.swift`

<small>`Providers/DeviceProvider.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/DeviceProvider.swift)</small>

## extension `Notification .Name`

## class `DeviceProvider : ObservableObject`

### `initializeBluetoothBindingsIfNeeded()`

Initialize Bluetooth bindings - call this when Bluetooth features are needed
This is separate from init to avoid triggering Bluetooth permission dialog at app startup

### `startDiscovery(timeout: TimeInterval = 5.0)`

Start scanning for devices
- Parameter timeout: Scan duration in seconds

### `stopDiscovery()`

Stop scanning for devices

### `connect(to device: BtDevice)`

Connect to a device
- Parameter device: The device to connect to

### `disconnect()`

Disconnect from the current device

### `unpair()`

Unpair the current device (disconnect and clear pairing)

### `startReconnecting()`

Begin the coordinator-owned reconnection policy.

### `stopReconnecting()`

Stop pending coordinator-owned reconnection work.

### `setFirmwareUpdateInProgress(_ inProgress: Bool)`

Set firmware update in progress state

### `prepareDFU()`

Prepare for DFU (firmware update)

### `getAudioStream()`

Get an audio stream from the connected device

### `getAudioCodec()`

Get the audio codec of the connected device

### `getFeatures()`

Get the features supported by the connected device

### `isWifiSyncSupported()`

Check if the connected device supports WiFi sync

### `setLedDimRatio(_ ratio: Int)`

Set the LED dim ratio (0-100)

### `getLedDimRatio()`

Get the LED dim ratio

### `setMicGain(_ gain: Int)`

Set the microphone gain (0-100)

### `getMicGain()`

Get the microphone gain

### `setupWifiSync(ssid: String, password: String)`

Setup WiFi sync with credentials

### `startWifiSync()`

Start WiFi sync

### `stopWifiSync()`

Stop WiFi sync

### `getButtonStream()`

Get a stream of button press events

### `getAccelerometerStream()`

Get a stream of accelerometer data
