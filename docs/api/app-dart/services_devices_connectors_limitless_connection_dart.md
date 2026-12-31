# `limitless_connection.dart`

<small>`services/devices/connectors/limitless_connection.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/connectors/limitless_connection.dart)</small>

## class `LimitlessDeviceConnection extends DeviceConnection`

### `_connect(Function(String deviceId, DeviceConnectionState state)? onConnectionStateChanged)`

### `_listenForTransportReconnects()`

### `_completeInitialSetup(int epoch)`

### `_disconnect()`

### `onPhysicalConnectionLost()`

### `stopCustomLiveAudioWatch()`

### `_closeCustomLiveAudioWatch()`

### `_attachRxSubscription()`

### `_handleTransportReconnected()`

### `_reinitializeAfterReconnect(int epoch)`

### `setRealtimeAudioSuppressed(bool suppressed)`

### `onNetworkSocketReconnected()`

### `unpair()`

### `_resetClockDriftCapture()`

### `_awaitPreSyncClock(Duration timeout)`

### `_tryCaptureClockDrift(List<int> data)`

Records pendant−phone drift from a Type-8 clock notification.

Only the first pre-sync reading is kept; later Type-8s (post SetCurrentTime)
would show ~0 drift and must not overwrite the offline-page correction.

### `_initialize(int epoch)`

### `_handleNotification(List<int> data)`

### `_handleRealTimePayload(List<int> payload)`

Handle reassembled payload in real-time mode

### `_publishAudioFrames(List<List<int>> frames)`

### `_resetProtocolSessionForReconnect()`

### `_cancelStreamHealthWatch()`

### `_handlePendantMessage(List<int> payload)`

### `_handleStorageBuffer(List<int> storageData)`

### `_parseFlashPageInfo(List<int> flashPageData)`

### `_extractOpusFramesFromFlashPage(List<int> flashPageData)`

### `_hasAudioSubfields(List<int> flashPageData)`

Check if flash page data contains any audio subfields (0x12 inside 0x1a wrappers).
Returns true for audio pages, false for diagnostic pages (firmware logs, RTOS snapshots, etc.).

### `_extractOpusRecursive(List<int> data, int start, int end, List<List<int>> frames)`

### `_extractOpusFrames(List<int> data)`

Observed pattern in BLE data:
- 0x22 (marker)
- Length byte(s) (varint)
- Opus frame starting with TOC byte

### `_isValidOpusToc(int byte)`

Check if byte is a valid Opus TOC byte for pendant audio

### `_encodeVarint(int value)`

Encode variable-length integer

### `_decodeVarint(List<int> data, int pos)`

Decode variable-length integer

### `_parseBlePacket(List<int> data)`

Parse BLE packet to extract index, sequence, number of fragments, and payload

### `_encodeField(int fieldNum, int wireType, List<int> value)`

### `_encodeBytesField(int fieldNum, List<int> data)`

### `_encodeMessage(int fieldNum, List<int> msgBytes)`

### `_encodeInt64Field(int fieldNum, int value)`

### `_encodeInt32Field(int fieldNum, int value)`

### `_encodeBleWrapper(List<int> payload)`

### `_encodeRequestData()`

### `_encodeSetCurrentTime(int timestampMs)`

Pattern: 0x32 (marker), payload contains current time in milliseconds

### `_encodeAcknowledgeProcessedData(int upToIndex)`

### `acknowledgeProcessedData(int upToIndex)`

### `_encodeGetDeviceStatus()`

### `getStorageStatus()`

Get storage status

### `getFlashPageCount()`

Get count of available flash pages

### `enableBatchMode()`

Enable batch mode to download stored flash pages (offline recordings)

### `disableBatchMode()`

Disable batch mode and switch back to real-time streaming

### `enableRealTimeMode()`

Switch back to real-time mode

### `getFlashPageStream()`

### `extractFramesFromBuffer()`

### `_tryParseFlashPageTimestamp()`

Try to parse flash page timestamp from the accumulated buffer

### `clearBuffer()`

### `resetFlashPageTimestamp()`

### `extractFramesWithSessionInfo()`

Extract opus frames from buffer along with session marker info
Returns map with: opus_frames, timestamp_ms, did_start_session, did_stop_session, etc.
This combines frame extraction with session marker parsing

### `extractOpusFramesFromPage(List<int> flashPageData)`

### `_tryParseButtonStatus(List<int> data)`

### `_tryParseDeviceStatus(List<int> data)`

### `_parseStorageStateFromDeviceStatus(List<int> data, int start, int end)`

### `parseStorageBuffer(List<int> data)`

### `_parseFlashPageSessionMarkers(List<int> flashPageData)`

### `performRetrieveBatteryLevel()`

### `performGetAudioCodec()`

### `performCameraStartPhotoController()`

### `performCameraStopPhotoController()`

### `_encodeSetLedBrightness(int brightness)`

### `performSetLedDimRatio(int ratio)`

### `performGetLedDimRatio()`

### `performSetMicGain(int gain)`

### `getDeviceInfo()`

### `unpairWithoutReset()`

### `unpairAndReset()`
