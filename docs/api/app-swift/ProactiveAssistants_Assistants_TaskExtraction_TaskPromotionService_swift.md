# `TaskPromotionService.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/TaskPromotionService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/TaskPromotionService.swift)</small>

## actor `TaskPromotionService`

Event-driven service that promotes top-ranked staged tasks to action_items.
Fires when a user completes/deletes a task, on app startup, and on a 5-minute safety-net timer.
Purely programmatic — no AI calls. One task at a time via the backend promote endpoint.

### `start()`

Promote any pending staged tasks immediately on service start, then keep a
short safety-net ticking to catch anything that slips through event-driven paths.

### `stop()`

### `processOwnerChangeNotificationForTesting()`

## struct `Operations`
