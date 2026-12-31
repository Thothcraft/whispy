# `MemoryAssistant.swift`

<small>`ProactiveAssistants/Assistants/MemoryExtraction/MemoryAssistant.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/MemoryExtraction/MemoryAssistant.swift)</small>

## actor `MemoryAssistant : ProactiveAssistant`

Memory extraction assistant that identifies facts and wisdom from screen content

### `shouldAnalyze(frameNumber: Int, timeSinceLastAnalysis: TimeInterval)`

### `analyze(frame: CapturedFrame)`

### `handleResult(_ result: AssistantResult, sendEvent: @escaping @Sendable (String, [String: Any]) -> Void)`

### `onAppSwitch(newApp: String)`

### `clearPendingWork()`

### `stop()`

### `processFrame(_ frame: CapturedFrame)`
