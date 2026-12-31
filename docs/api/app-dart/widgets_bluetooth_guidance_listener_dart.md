# `bluetooth_guidance_listener.dart`

<small>`widgets/bluetooth_guidance_listener.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/bluetooth_guidance_listener.dart)</small>

## class `BluetoothGuidanceListener extends StatefulWidget`

Presents a single recovery prompt for a blocked BLE operation. Providers and
transports publish state only; this widget owns BuildContext and dialogs.

## class `_BluetoothGuidanceListenerState extends State<BluetoothGuidanceListener>`

### `initState()`

### `didUpdateWidget(covariant BluetoothGuidanceListener oldWidget)`

### `dispose()`

### `_schedulePresentation()`

### `_present(BluetoothReadiness readiness, BluetoothGuidance guidance, BuildContext promptContext)`

### `_retryBlockedOperation(BluetoothUse use)`
