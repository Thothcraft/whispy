# `MemoryExportDestination.swift`

<small>`MainWindow/Pages/MemoryExport/MemoryExportDestination.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryExport/MemoryExportDestination.swift)</small>

## enum `MemoryExportDestination : String, CaseIterable, Identifiable, Sendable`

## enum `MCPExecuteKind : Equatable`

How the primary connection button performs setup.
- `.directoryApp`: opens an approved provider directory listing. Provider
consent completes the connection, then Omi refreshes the OAuth grant.
- `.localAutonomous`: deterministic local CLI/config/file work.
- `.browserAutonomous`: open the cloud connector in the user's default
signed-in browser and use native macOS automation, with assisted fallback
on blockers. Currently unmapped: ChatGPT/Claude moved to `.assisted`
because cross-browser AX automation is too brittle — see
docs/cloud-connectors-roadmap.md before mapping anything back here.
- `.assisted`: deterministic open + copy, with an on-screen guidance card
for cloud connectors. The user performs the final paste/click.

### `clipboardText(for markdown: String)`

### `mcpSetup(key: String)`

Per-client instructions for wiring Omi memory in over MCP, rendered with the user's key.

### `omiExecutionTask(key: String) -> (title: String, body: String)`

Title + body for an Omi task that asks Omi to perform this connection
autonomously (driving the browser/terminal) via the standard execute flow.

### `guidedBrowserSetupTask(key: String, browserName: String) -> (title: String, body: String)`

### `assistedSetupFields(key: String)`

Field-by-field payload for assisted cloud setup — rendered as copy rows on
the on-screen guidance card so the user transfers one value at a time.

### `assistedSetupSections(key: String)`

Sectioned field payload for assisted cloud setup. Use sections when the
provider form hides some fields behind an advanced disclosure.
