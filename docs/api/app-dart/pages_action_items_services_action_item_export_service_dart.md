# `action_item_export_service.dart`

<small>`pages/action_items/services/action_item_export_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/action_items/services/action_item_export_service.dart)</small>

## enum `ExportResult`

## class `ActionItemExportService`

Headless single-item exporter used by the bulk-export flow.

Returns [ExportResult.success] on success, [ExportResult.alreadyExported]
when the item was previously exported, or [ExportResult.failed] on auth
failure or platform error. The caller (provider) aggregates outcomes into
a single snackbar, so this service deliberately stays quiet — no UI side
effects.

### `export(ActionItemWithMetadata item, TaskIntegrationApp platform)`

### `_exportTodoist(ActionItemWithMetadata item)`

### `_exportAsana(ActionItemWithMetadata item)`

### `_exportGoogleTasks(ActionItemWithMetadata item)`

### `_exportClickUp(ActionItemWithMetadata item)`

### `_exportAppleReminders(ActionItemWithMetadata item)`
