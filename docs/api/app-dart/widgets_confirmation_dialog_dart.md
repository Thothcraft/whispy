# `confirmation_dialog.dart`

<small>`widgets/confirmation_dialog.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/confirmation_dialog.dart)</small>

## class `ConfirmationDialog extends StatefulWidget`

Legacy adapter over [OmiAlertDialog]; new code calls `showOmiConfirm` /
`showOmiConfirmWithOptOut` (docs/ux-contract.md §4).

Cancel is always shown ([cancelText], default "Cancel"). If [onCancel] does not close the
dialog itself, Cancel closes it anyway, so a question can never be left with one answer. A
dialog with only one sensible answer is an alert: use `showOmiAlert`.

[checkboxText] adds a tappable "Don't ask again" row. Set [destructive] when [confirmText]
destroys something.

## class `_ConfirmationDialogState extends State<ConfirmationDialog>`

### `initState()`

### `_updateCheckboxValue(bool value)`

### `_cancel()`

### `build(BuildContext context)`
