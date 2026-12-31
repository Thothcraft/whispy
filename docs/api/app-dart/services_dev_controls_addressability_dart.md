# `addressability.dart`

<small>`services/dev_controls/addressability.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/dev_controls/addressability.dart)</small>

## enum `AuthPhase`

## enum `CapturePhase`

## enum `BlePhase`

## enum `WalPhase`

## enum `LoadPhase`

## class `FlagState`

Spine B supplies this projection, not its mutable flag store. No values of
arbitrary type, experimental payloads, or unregistered IDs cross this seam.

## class `AddressabilityRefused implements Exception`

## class `ControlReadinessTimeout implements Exception`

## class `ControlsV2`

## class `AppAddressability implements AddressableNavigator`

Production navigation adapter, used both by the eligible VM handler and
surface tests. No injected page builders and no alternate test route table.
