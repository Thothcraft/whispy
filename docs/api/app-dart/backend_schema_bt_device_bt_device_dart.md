# `bt_device.dart`

<small>`backend/schema/bt_device/bt_device.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/bt_device/bt_device.dart)</small>

## enum `ImageOrientation`

## enum `BleAudioCodec`

### `isOpusSupported()`

### `toFormattedString()`

### `getFramesPerSecond()`

### `getFramesLengthInBytes()`

### `getFrameSize()`

## enum `DeviceType`

## extension `DeviceTypeAnalytics on DeviceType`

## class `BtDevice`

### `shortId(String id)`

### `updateDeviceInfo(DeviceConnection? conn)`

### `getDeviceInfo(DeviceConnection? conn)`

### `_getDeviceInfoFromRayBanMeta()`

### `_getDeviceInfoFromOmi(DeviceConnection conn)`

### `_getDeviceInfoFromAppleWatch(AppleWatchDeviceConnection conn)`

### `_getDeviceInfoFromBee(DeviceConnection conn)`

### `_getDeviceInfoFromPlaud(PlaudDeviceConnection conn)`

### `_getDeviceInfoFromFieldy(DeviceConnection conn)`

### `_getDeviceInfoFromFriendPendant(DeviceConnection conn)`

### `_getDeviceInfoFromLimitless(LimitlessDeviceConnection conn)`

### `getFirmwareWarningTitle()`

Returns firmware warning title for this device type
Empty string means no warning needed

### `getFirmwareWarningMessage()`

Returns firmware warning message for this device type
Empty string means no warning needed

### `fromJson(Map<String, dynamic> json)`

### `toJson()`

## Functions

### `mapCodecToName(BleAudioCodec codec)`

### `mapNameToCodec(String codec)`

### `mapCodecToSampleRate(BleAudioCodec codec)`

### `mapCodecToBitDepth(BleAudioCodec codec)`

### `_deviceTypeFromJson(dynamic raw)`
