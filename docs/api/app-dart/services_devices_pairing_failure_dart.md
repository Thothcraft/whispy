# `pairing_failure.dart`

<small>`services/devices/pairing_failure.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/pairing_failure.dart)</small>

## Functions

### `pairingBlockFromNativeScan(String reason)`

Closed reasons `OmiBleManager.startScan` reports before it scans.
`no_adapter` and `scanner_unavailable` stay distinct from radio-off so the
funnel can see those quiet returns. The user-facing copy can still match
Bluetooth off.

### `iosMajorVersion(String systemVersion)`

Major iOS version from `systemVersion` (`"18.1.2"` → 18). Unparseable is 0.

### `classifyDeviceConnectError(Object error)`
