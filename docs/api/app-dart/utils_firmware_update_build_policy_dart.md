# `firmware_update_build_policy.dart`

<small>`utils/firmware_update_build_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/firmware_update_build_policy.dart)</small>

## class `FirmwareUpdateBuildPolicy`

Firmware-update capabilities that differ between the standard app and the
Ray-Ban DAT build.

MWDATCore embeds SwiftProtobuf, so the DAT build intentionally omits the
native mcumgr plugin used for Omi pendant firmware updates. OpenGlass uses
its independent Wi-Fi OTA path and remains available in both builds.

### `isOpenGlassDevice(BtDevice? device)`

### `allowsFirmwareUpdateForDevice(BtDevice? device)`
