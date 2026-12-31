# `delete_account.dart`

<small>`pages/settings/delete_account.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/delete_account.dart)</small>

## class `DeleteAccount extends StatefulWidget`

Account deletion: reason → feedback → typed confirmation. Each step is its own route, so the
iOS edge swipe and system back step back one step. This widget is step 1 and owns the flow.

## class `_DeleteAccountFlow`

What the reader has entered so far, shared by the three steps.

### `dispose()`

## class `_DeleteAccountState extends State<DeleteAccount>`

### `initState()`

### `didChangeDependencies()`

### `dispose()`

### `_label(String key) => switch (key)`

### `build(BuildContext context)`

## class `_DeletePauseInsteadStep extends StatefulWidget`

Offered between the reason and feedback steps when the reason suggests a pause solves it:
recording stops, everything is kept, and the user can come back anytime. Pausing is the
primary action; continuing the deletion stays possible but secondary.

## class `_DeletePauseInsteadStepState extends State<_DeletePauseInsteadStep>`

### `_pause()`

### `build(BuildContext context)`

## class `_DeleteFeedbackStep extends StatelessWidget`

### `build(BuildContext context)`

## class `_DeleteConfirmStep extends StatefulWidget`

## class `_DeleteConfirmStepState extends State<_DeleteConfirmStep>`

### `initState()`

### `_loadPending()`

### `setState(()`

### `_confirmDelete()`

### `build(BuildContext context)`

## class `_Reason`

## class `_DeletionPendingNotice extends StatelessWidget`

Server-held recordings survive the reported grace window; phone-only audio does not.

### `build(BuildContext context)`
