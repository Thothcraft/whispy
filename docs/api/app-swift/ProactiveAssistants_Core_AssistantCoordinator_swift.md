# `AssistantCoordinator.swift`

<small>`ProactiveAssistants/Core/AssistantCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/AssistantCoordinator.swift)</small>

## class `AssistantCoordinator`

### `unregister(identifier: String)`

Unregister an assistant
- Parameter identifier: The identifier of the assistant to remove

### `assistant(withIdentifier id: String) -> (any ProactiveAssistant)`

Get an assistant by identifier

### `setEventCallback(_ callback: @escaping (String, [String: Any]) -> Void)`

Set the callback for sending events to Flutter
- Parameter callback: Function that takes event type and data

### `sendEvent(type: String, data: [String: Any])`

Send an event to Flutter

### `checkContextSwitch(newApp: String, newWindowTitle: String?)`

### `trackFrame(_ frame: CapturedFrame)`

Keep the latest frame reference fresh (call on every capture, even during delay).

### `distributeFrame(_ frame: CapturedFrame)`

Distribute a captured frame to all enabled assistants
- Parameter frame: The captured frame to analyze

### `distributeFrameDuringDelay(_ frame: CapturedFrame)`

Distribute a frame only to assistants that opted into receiving frames during the delay period.
Used for time-sensitive detections like refocus tracking.

### `notifyAppSwitch(newApp: String)`

Notify all assistants of an app switch (legacy onAppSwitch callback).
Context switch detection is handled separately via `checkContextSwitch`.

### `clearAllPendingWork()`

Clear pending work for all assistants

### `stopAll()`

Stop all assistants

### `registerDefaultAssistants()`

Register the default set of assistants
