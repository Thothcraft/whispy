# `device_settings.dart`

<small>`pages/settings/device_settings.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/device_settings.dart)</small>

## class `DeviceSettings extends StatefulWidget`

The one device page: status, controls, sync, firmware, device information and Forget Device.

Canonical implementation. It is reached from the Settings drawer, the capture "connect" flow,
the home-screen quick action, and (through the `ConnectedDevice` alias in
`pages/home/device.dart`) the header battery pill.

## class `_DeviceSettingsState extends State<DeviceSettings>`

### `initState()`

### `dispose()`

### `_loadDeviceFeatures()`

### `setState(()`

### `_updateDimRatio(double value)`

### `_updateMicGain(double value)`

### `_showBrightnessSheet()`

### `_showMicGainSheet()`

### `_doubleTapActionLabel(int action)`

### `_pickDoubleTapAction()`

### `_findDevice(DeviceProvider provider)`

### `_rayBanMetaCameraStatus(DeviceProvider provider)`

### `_captureRayBanMetaPhoto()`

### `_openProductUpdate(DeviceProvider provider)`

### `_confirmRollback(DeviceProvider provider)`

### `_openChargingHelp(DeviceProvider provider)`

### `_clearStoredDevice()`

### `_leavePage()`

### `_forgetDevice(DeviceProvider provider)`

### `_unpairLimitless(DeviceProvider provider)`

### `_customizationGroup(BtDevice? device, DeviceProvider provider)`

### `_deviceGroup(DeviceProvider provider)`

### `_forgetGroup(DeviceProvider provider)`

### `build(BuildContext context)`

### `Builder(builder: (context)`

## extension `_DeviceLiveSections on _DeviceSettingsState`

### `Builder(builder: (context)`

### `_heardTodaySeconds(BuildContext context)`

Speech heard today: transcript time inside today's local day across the
loaded conversations, plus the active live episode's own interval since
its start or anchor, merged so nothing is counted twice. A pendant that
streams without a break files its conversations under the session's start
day, so bucketing by that day hid today's speech.

### `_liveEpisodeStart(BuildContext context)`

The active live episode's own start: the server episode's start, kept
stable by the shared anchor across reconnects and restarts. Null when no
episode is live. Never the capture session's origin
(`liveCaptureStartedAt`): a pendant that streams without a break never
resets it, so it would name the whole session as heard.

### `_anchoredLiveEpisodeStart(EpisodeProvider e, CaptureProvider? capture, DateTime now)`

### `_rightNow(BuildContext context)`

### `_togglePause(CaptureProvider capture)`

## class `_PendingSyncChip extends StatelessWidget`

How much recording is waiting on the device to be synced ("4m 10s"), in the warning colour.

### `build(BuildContext context)`
