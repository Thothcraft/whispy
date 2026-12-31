# `SuggestionAssistantSettings.swift`

<small>`ProactiveAssistants/Assistants/Suggestions/SuggestionAssistantSettings.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/Suggestions/SuggestionAssistantSettings.swift)</small>

## class `SuggestionAssistantSettings`

### `applyUserEnabledChange(_ value: Bool)`

### `isAppExcluded(_ appName: String)`

Whether the app is excluded from screen analysis. Delegates to the single Rewind
exclusion list rather than keeping a second one — the user set those exclusions
once and expects them to mean "do not look at this".

### `resetToDefaults()`
