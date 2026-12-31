# `TaskAssistant.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/TaskAssistant.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/TaskAssistant.swift)</small>

## struct `TaskAssistantEventPayloadBox : @unchecked Sendable`

`@unchecked Sendable` carrier for the non-Sendable `[String: Any]` event
payload captured by a `@MainActor` `Task` in `processFrame`.

## actor `TaskAssistant : ProactiveAssistant`

Task extraction assistant that identifies tasks and action items from screen content
Uses single-stage Gemini tool calling with vector + FTS5 search for deduplication

### `parseDueDate(from inferredDeadline: String?)`

Parse an inferred deadline string into a Date, or default to end of today.
Tries ISO8601, then common natural language patterns.

### `testAnalyze(jpegData: Data, appName: String, binding: ScreenTaskFrameBinding)`

Run the extraction pipeline on arbitrary JPEG data without side effects (no saving, no events).
Used by the test runner to replay past screenshots.
Returns (results, searchCount) — results is one entry per extracted task plus one
terminator entry (no_task_found/reject_task) when no tasks were extracted.

### `shouldAnalyze(frameNumber: Int, timeSinceLastAnalysis: TimeInterval)`

### `analyze(frame: CapturedFrame)`

### `onAppSwitch(newApp: String)`

### `onContextSwitch(departingFrame: CapturedFrame?, newApp: String, newWindowTitle: String?)`

### `clearPendingWork()`

### `stop()`

### `uniqued(_ values: [String], into seen: inout Set<String>)`

### `executeKeywordSearch(query: String)`

Execute FTS5 keyword search (searches both action_items and staged_tasks)
