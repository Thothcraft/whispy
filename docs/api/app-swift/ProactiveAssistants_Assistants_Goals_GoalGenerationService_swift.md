# `GoalGenerationService.swift`

<small>`ProactiveAssistants/Assistants/Goals/GoalGenerationService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/Goals/GoalGenerationService.swift)</small>

## class `GoalGenerationService`

### `onConversationCreated()`

Called after each conversation is saved.
Removes stale goals and checks if a day has passed since last generation.

### `generateNow()`

Manual trigger that bypasses the daily check
