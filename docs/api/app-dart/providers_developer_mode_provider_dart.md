# `developer_mode_provider.dart`

<small>`providers/developer_mode_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/developer_mode_provider.dart)</small>

## class `DeveloperModeProvider extends BaseProvider`

### `_onWebhookTextChanged()`

### `_switchWebhook(String type, bool enabled, void Function(bool enabled) showSwitch)`

Shows the [type] webhook's switch at [enabled] and asks the server to turn that webhook on or off.
If the server does not confirm it, the webhook did not change, so the switch goes back and an
error is shown.

### `getWebhooksStatus()`

### `initialize()`

### `_loadWebhookUrl('audio_bytes', (url)`

### `_savesWebhook(String type)`

Whether Save writes the [type] webhook. One whose URL could not be read is written only once one
of its fields is edited: its cached text may be stale or empty, and an empty URL turns it off.

### `saveSettings()`

Saves webhook URLs and, outside release builds, the custom backend URL. Resolves whether
they were saved.

### `discardWebhookChanges()`

Puts the webhook fields back to their last saved values (the "Discard" answer).

### `setIsLoading(bool value)`

### `onTranscriptionDiagnosticChanged(bool value)`

### `onVadGateChanged(bool value)`

### `notifyListeners()`

### `dispose()`
