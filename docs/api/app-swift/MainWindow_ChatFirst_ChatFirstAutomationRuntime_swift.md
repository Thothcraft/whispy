# `ChatFirstAutomationRuntime.swift`

<small>`MainWindow/ChatFirst/ChatFirstAutomationRuntime.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/ChatFirstAutomationRuntime.swift)</small>

## class `ChatFirstAutomationRuntime : ObservableObject`

### `install()`

### `uninstall()`

### `registerGoalsPage(setFocus: @escaping AsyncBool, openRelatedTasks: @escaping AsyncBool)`

### `unregisterGoalsPage()`

### `registerTasksPage(toggleTask: @escaping AsyncBool)`

### `unregisterTasksPage()`

### `unregisterCapturePage()`

### `registerChatPage(requestPromptMaterialization: @escaping AsyncBool)`

### `unregisterChatPage()`

## enum `QuestionSelection : String`

## enum `ChatFirstQuestionAutomationSelectionPolicy`

Extracts only the selected opaque option identifier from the real question
card payload. It deliberately never returns the question text, option label,
prepared answer, subject, or an arbitrary caller-supplied option ID.
