# `app_dialog.dart`

<small>`utils/alerts/app_dialog.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/alerts/app_dialog.dart)</small>

## class `AppDialog`

Legacy context-free adapter over [OmiAlertDialog], for providers and services that only have
the global navigator. Code with a `BuildContext` calls `showOmiConfirm` / `showOmiAlert`.

Every button closes the dialog after running its callback. With [singleButton] the dialog is an
information alert: one [okButtonText] (default OK) that runs [onCancel].

### `run(Function? callback)`
