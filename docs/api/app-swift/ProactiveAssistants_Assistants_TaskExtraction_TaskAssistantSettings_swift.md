# `TaskAssistantSettings.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/TaskAssistantSettings.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/TaskAssistantSettings.swift)</small>

## class `TaskAssistantSettings`

### `isAppAllowed(_ appName: String)`

Check if an app is allowed for task extraction

### `isWindowAllowed(appName: String, windowTitle: String?)`

For browser apps, check if the window title matches any keyword.
Non-browser apps always pass this check.

### `allowApp(_ appName: String)`

Add an app to the allowed list

### `disallowApp(_ appName: String)`

Remove an app from the allowed list

### `addBrowserKeyword(_ keyword: String)`

Add a browser keyword

### `removeBrowserKeyword(_ keyword: String)`

Remove a browser keyword

### `resetPromptToDefault()`

Reset only the analysis prompt to default

### `resetToDefaults()`

Reset all Task Assistant settings to defaults
