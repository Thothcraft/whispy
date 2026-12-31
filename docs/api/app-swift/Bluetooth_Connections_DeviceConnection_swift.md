# `DeviceConnection.swift`

<small>`Bluetooth/Connections/DeviceConnection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Connections/DeviceConnection.swift)</small>

## enum `DeviceConnectionError : LocalizedError`

Device connection errors

## struct `OrientedImage`

Image with orientation data from OpenGlass camera

## struct `AccelerometerData`

Accelerometer and gyroscope data from device
Ported from: omi/app/lib/services/devices/omi_connection.dart

## protocol `DeviceConnectionDelegate : AnyObject`

### `deviceConnection(_ connection: DeviceConnection, didDisconnectUnexpectedly device: BtDevice)`

Called when device disconnects unexpectedly during an operation

## protocol `DeviceConnection : AnyObject, StorageSyncTransport`

### `unpair()`

Unpair the device (clear pairing info)

### `connect()`

Connect to the device

### `disconnect()`

Disconnect from the device

### `isConnected()`

Check if connected

### `ping()`

Ping the device to verify connection

### `getBatteryLevel()`

Get current battery level (0-100, or -1 if unavailable)

### `getBatteryLevelStream()`

Get a stream of battery level updates

### `getAudioCodec()`

Get the audio codec used by the device

### `getAudioStream()`

Get a stream of audio data from the device

### `getButtonState()`

Get the current button state

### `getButtonStream()`

Get a stream of button press events

### `getStorageList()`

Get list of storage files/lengths

### `writeToStorage(fileNum: Int, command: Int, offset: Int)`

Write command to storage

### `getStorageStream()`

Get a stream of storage data

### `hasPhotoStreaming()`

Check if device has photo streaming capability

### `startPhotoCapture()`

Start photo capture controller

### `stopPhotoCapture()`

Stop photo capture controller

### `getImageStream()`

Get a stream of images from the camera

### `getAccelerometerStream()`

Get a stream of accelerometer/gyroscope data

### `playHaptic(level: Int)`

Play haptic feedback (1=20ms, 2=50ms, 3=500ms)

### `getFeatures()`

Get device feature flags

### `setLedDimRatio(_ ratio: Int)`

Set LED dim ratio (0-100)

### `getLedDimRatio()`

Get LED dim ratio

### `setMicGain(_ gain: Int)`

Set microphone gain (0-100)

### `getMicGain()`

Get microphone gain

### `isWifiSyncSupported()`

Check if WiFi sync is supported

### `setupWifiSync(ssid: String, password: String)`

Setup WiFi sync with credentials

### `startWifiSync()`

Start WiFi sync

### `stopWifiSync()`

Stop WiFi sync

### `getWifiSyncStatusStream()`

Get a stream of WiFi sync status updates

## class `BaseDeviceConnection : DeviceConnection`

### `prepareDeviceAfterConnect()`

Device-specific setup after the transport and shared metadata are ready.
The base lifecycle calls this exactly once per session generation.

### `teardownDevice()`

Device-specific cleanup before the transport is disposed.
The base lifecycle calls this at most once per session generation.

### `performDeviceUnpair()`

Optional device-side unpair command, invoked before teardown.

### `isConnected()`

### `ping()`

### `updateDeviceInfo()`

Update device info from device information service

### `getBatteryLevel()`

### `getBatteryLevelStream()`

### `getAudioCodec()`

### `getAudioStream()`

### `getButtonState()`

### `getButtonStream()`

### `getStorageList()`

### `writeToStorage(fileNum: Int, command: Int, offset: Int)`

### `getStorageStream()`

### `hasPhotoStreaming()`

### `startPhotoCapture()`

### `stopPhotoCapture()`

### `getImageStream()`

### `getAccelerometerStream()`

### `parseInt16(at offset: Int)`

### `playHaptic(level: Int)`

### `getFeatures()`

### `setLedDimRatio(_ ratio: Int)`

### `getLedDimRatio()`

### `setMicGain(_ gain: Int)`

### `getMicGain()`

### `isWifiSyncSupported()`

### `setupWifiSync(ssid: String, password: String)`

### `startWifiSync()`

### `stopWifiSync()`

### `getWifiSyncStatusStream()`
