# `rayban_meta_setup_sheet.dart`

<small>`widgets/rayban_meta_setup_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/rayban_meta_setup_sheet.dart)</small>

## class `RayBanMetaSetupSheet extends StatefulWidget`

Guided setup for Ray-Ban Meta glasses.

Walks the user through whatever is still missing, in plain language:
Meta AI authorization (full mode), glasses camera permission, or — on
builds without the Meta toolkit — an honest explanation of audio-only
mode. Pops with `true` when the glasses are ready to connect.

### `show(BuildContext context)`

Returns true when setup finished and the device is ready to connect.

## enum `_SetupStep`

## class `_RayBanMetaSetupSheetState extends State<RayBanMetaSetupSheet>`

### `initState()`

### `dispose()`

### `_refreshStep()`

### `_setStep(_SetupStep step)`

### `_startRegistration()`

### `_requestCameraPermission()`

### `build(BuildContext context)`

### `_buildStepContent(BuildContext context)`
