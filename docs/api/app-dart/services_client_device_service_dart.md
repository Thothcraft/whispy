# `client_device_service.dart`

<small>`services/client_device_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/client_device_service.dart)</small>

## enum `DeviceProvenanceType`

Stable device-type labels returned by [ClientDeviceService.deviceProvenanceType].

The UI layer resolves these to localized strings via `context.l10n`.

## class `ClientDeviceService`

Shared stable per-installation device identity for provenance (not notifications-only).

### `initialize()`

### `_loadOrCreateDeviceIdHash()`
