# `ChatLabView.swift`

<small>`MainWindow/Pages/ChatLabView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/ChatLabView.swift)</small>

## struct `LabQuestion : Identifiable`

## struct `LabEvaluation : Identifiable`

## struct `LabPromptVersion : Identifiable`

## struct `PromptHistoryEntry : Identifiable`

A historical prompt version with production rating data

## class `ChatLabViewModel : ObservableObject`

### `loadDefaultQuestions()`

### `loadPromptHistory()`

Load prompt version history by checking git commits that modified the prompt files,
then fetch ratings from the Omi backend API and attribute them to each version.

### `loadCurrentPrompt()`

### `runAllQuestions()`

### `generateNextVersion()`

### `saveAsNewVersion(name: String)`

## struct `ChatLabView : View`

## class `ChatLabWindowManager`

### `openWindow(chatProvider: ChatProvider? = nil)`
