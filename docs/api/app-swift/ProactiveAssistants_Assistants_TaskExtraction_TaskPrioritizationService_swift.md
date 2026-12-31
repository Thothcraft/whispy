# `TaskPrioritizationService.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/TaskPrioritizationService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/TaskPrioritizationService.swift)</small>

## actor `TaskPrioritizationService`

Service that re-ranks staged tasks by relevance to the user's profile,
goals, and task engagement history. Runs every hour and sends a bounded,
rotating window of staged tasks to Gemini.
Scores are persisted to SQLite staged_tasks table, then synced to backend.

### `start()`

### `stop()`

### `forceFullRescore()`

Force a full re-scoring (e.g. from settings button).

## struct `TaskPrioritizationRunPolicy : Sendable`

## struct `Window <Element>`

## struct `ReRankedTask : Codable`

## enum `CodingKeys : String, CodingKey`

## enum `CodingKeys : String, CodingKey`
