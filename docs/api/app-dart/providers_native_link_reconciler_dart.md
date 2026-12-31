# `native_link_reconciler.dart`

<small>`providers/native_link_reconciler.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/native_link_reconciler.dart)</small>

## class `NativeLinkReconciler`

Native owns the BLE link and Dart mirrors it. Any lost device-ready (a
launch connect that timed out, a retired transport, a dropped callback)
otherwise leaves the UI disconnected over a live link until the app is
killed. On foreground, re-adopt a link native already holds: native answers
manageDevice for a connected peripheral by replaying device-ready, so this
never touches the radio and never starts a physical connect.

### `bindAppLifecycle()`

### `_disconnectedPairedDeviceId()`

The paired device id while the mirror shows it disconnected, else null.

### `reconcile()`

### `dispose()`
