# `firmware_mixin.dart`

<small>`pages/home/firmware_mixin.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/firmware_mixin.dart)</small>

## enum `FirmwareUpdateFailure`

Why an Omi firmware update stopped, so the page can say what happened and what to do.

## mixin `FirmwareMixin <T extends StatefulWidget> on State<T>`

### `_fail(FirmwareUpdateFailure failure)`

### `setState(()`

### `clearFirmwareFailure()`

Clears a previous failure before retrying.

### `_startFirmwareTelemetry(BtDevice device, String protocol)`

### `killMcuUpdateManager()`

### `_verifyInstallation(BtDevice device)`

### `downloadFirmware()`

Downloads the firmware. Returns false (and sets [updateFailure]) when it could not.

## Functions

### `firmwareNotInstalledMessage(AppLocalizations l10n, BtDevice? device, String observedVersion)`

The `not_installed` failure copy. On CV1 pendants with the stock bootloader the staged image is
erased at boot, so retrying cannot install it and repeated updates are discouraged
(`omi/firmware/docs/cv1-manufacturing-and-field-recovery.md`): CV1 points to support instead.
