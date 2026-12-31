# `developer.dart`

<small>`pages/settings/developer.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/developer.dart)</small>

## class `DeveloperSettingsPage extends StatelessWidget`

Developer Settings: developer tools only (D4) — creator payouts, debug logs, API keys, MCP,
webhooks, experiments and custom firmware. Everyday settings live in top-level Settings.

Every switch applies when flipped. Webhook URLs and the custom backend URL wait for Save, and
leaving with unsaved edits asks first (chat-apps-settings #2, nav #24).

### `build(BuildContext context)`

## class `_DeveloperSettingsPageView extends StatefulWidget`

## class `_DeveloperSettingsPageState extends State<_DeveloperSettingsPageView>`

### `initState()`

### `_shareOrigin()`

### `_confirmDiscard(DeveloperModeProvider provider)`

Asks before throwing away unsaved webhook or backend URL edits. Resolves whether the page may close.

### `_shareLogs()`

### `_pickFirmware(DeviceProvider provider)`

### `_buildDebugLogs()`

### `_buildCustomBackendUrl(DeveloperModeProvider provider)`

### `_buildWebhooks(DeveloperModeProvider provider)`

### `_buildExperimental(DeveloperModeProvider provider)`

### `_buildFirmware()`

### `build(BuildContext context)`

## class `_DeveloperTextField extends StatelessWidget`

### `build(BuildContext context)`
