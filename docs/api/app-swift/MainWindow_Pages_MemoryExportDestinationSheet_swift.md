# `MemoryExportDestinationSheet.swift`

<small>`MainWindow/Pages/MemoryExportDestinationSheet.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryExportDestinationSheet.swift)</small>

## struct `MemoryExportCatalogEntry : Identifiable`

## enum `MemoryExportCatalog`

## struct `ExportsSection : View`

## struct `MemoryExportRow : View`

## struct `MemoryExportWorkspace`

## class `MemoryExportDestinationSheetModel : ObservableObject`

### `loadConfiguration()`

### `generateMCPKey()`

### `createNewAgentConnectionKey()`

### `testAgentConnection()`

### `copyToPasteboard(_ text: String, label: String)`

### `copyAgentSetupPrompt()`

### `open(_ url: URL)`

### `executeWithOmi(destination: MemoryExportDestination)`

Hand the whole setup to Omi: create a task and run it through the standard
execute flow (TasksStore.createTask + AgentPillsManager.spawn) — the same path
the floating-bar "Execute" button uses. No new execution flow.

### `run(destination: MemoryExportDestination)`

### `pickObsidianVault()`

### `openDestination(for destination: MemoryExportDestination, url: URL?)`

### `openInDefaultHandler(_ url: URL)`

## struct `MemoryExportDestinationSheet : View`
