# `omi_confirm_dialog.dart`

<small>`widgets/omi_confirm_dialog.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/omi_confirm_dialog.dart)</small>

## class `OmiConfirmDialog`

Legacy adapter over `showOmiConfirm`; new code calls that directly (docs/ux-contract.md §4).

Labels default to the localized "Confirm" / "Cancel"; pass a verb for [confirmLabel]. The
dialog is adaptive (Cupertino on iOS). [destructive] marks the confirm button red; when it is
not given it is inferred from [confirmColor] (anything but white counts as destructive, which
matches every existing caller: red/orange for delete, clear and cancel-sync, white for sync).

## class `ConfirmationResult`
