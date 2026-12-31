# `TaskDeduplicationService.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/TaskDeduplicationService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/TaskDeduplicationService.swift)</small>

## actor `TaskDeduplicationService`

Service that periodically scans staged tasks and uses Gemini AI to detect
and remove semantic duplicates BEFORE they are promoted to action items.
Only operates on staged_tasks — never touches action_items.

### `start()`

### `stop()`

## enum `CodingKeys : String, CodingKey`

## struct `DuplicateGroup : Codable`

## enum `CodingKeys : String, CodingKey`
