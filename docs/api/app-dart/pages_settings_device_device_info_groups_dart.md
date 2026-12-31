# `device_info_groups.dart`

<small>`pages/settings/device/device_info_groups.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/device/device_info_groups.dart)</small>

## class `DeviceInfoGroups extends StatelessWidget`

"Device Information" and "Hardware": what the device reports about itself. Each known value
copies on tap. The name and hardware rows are hidden while their value is unknown (a
disconnected device reports none of them); firmware and device id still say "Unknown".

For Ray-Ban Meta glasses the firmware row is replaced by microphone and camera readiness
([rayBanCameraStatus] resolves to 'granted', 'unavailable' or another permission state).

### `_truncate(String value)`

### `build(BuildContext context)`
