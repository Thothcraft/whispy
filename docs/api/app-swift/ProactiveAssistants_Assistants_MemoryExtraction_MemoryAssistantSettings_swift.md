# `MemoryAssistantSettings.swift`

<small>`ProactiveAssistants/Assistants/MemoryExtraction/MemoryAssistantSettings.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/MemoryExtraction/MemoryAssistantSettings.swift)</small>

## class `MemoryAssistantSettings`

### `applyUserSettingChange(_ setting: MemoryAssistantTelemetry.Setting, value: Bool)`

### `isAppExcluded(_ appName: String)`

Check if an app is excluded from memory extraction
(built-in list + user's custom list + Rewind privacy exclusions)

### `excludeApp(_ appName: String)`

Add an app to the memory extraction exclusion list

### `includeApp(_ appName: String)`

Remove an app from the memory extraction exclusion list

### `resetPromptToDefault()`

Reset only the analysis prompt to default

### `resetToDefaults()`

Reset all Memory Assistant settings to defaults
