# `task_integration_provider.dart`

<small>`providers/task_integration_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/task_integration_provider.dart)</small>

## class `TaskIntegrationProvider extends ChangeNotifier`

### `setSelectedApp(TaskIntegrationApp app)`

Set default app and save to backend.

Only publishes the selection after the server accepts it so local state
cannot claim a default that was never persisted. A save made while an
earlier one is in flight waits for it; a choice replaced before it is sent
is skipped, and a replaced choice never publishes.

### `resolveExportTarget()`

Resolve the saved choice before a bulk export. A platform default or the
first connected app is presentation state, never export authorization.

### `saveConnectionDetails(String appKey, Map<String, dynamic> details)`

Save connection details to backend

### `deleteConnection(String appKey)`

Delete connection details from backend

### `isAppConnected(TaskIntegrationApp app)`

Check if an app is connected/authenticated

### `getConnectionDetails(String appKey)`

Get connection details for a specific app

### `refresh()`

Trigger a refresh (called after OAuth completes)

### `clearUserData()`

### `dispose()`
