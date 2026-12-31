# `connection_guide_sheet.dart`

<small>`widgets/connection_guide_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/connection_guide_sheet.dart)</small>

## class `ConnectionGuideSheet extends StatelessWidget`

Pairing instructions per device, in the shared sheet shell (docs/ux-contract.md §2).

### `show(BuildContext context)`

Opens the guide. Picking a device opens its pairing steps on top; their Done closes both.

### `_buildDevices(BuildContext context)`

### `_onDeviceTapped(BuildContext context, DeviceGuideProduct product)`

### `build(BuildContext context)`

### `_buildDeviceGrid(BuildContext context, List<DeviceGuideProduct> devices)`

### `_buildDeviceCard(BuildContext context, DeviceGuideProduct product)`
