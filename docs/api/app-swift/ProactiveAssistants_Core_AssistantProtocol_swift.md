# `AssistantProtocol.swift`

<small>`ProactiveAssistants/Core/AssistantProtocol.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/AssistantProtocol.swift)</small>

## protocol `AssistantResult : Sendable`

Result from an assistant's analysis

### `toDictionary()`

Convert result to dictionary for Flutter communication

## protocol `ProactiveAssistant : Actor`

Protocol that all proactive assistants must implement

### `shouldAnalyze(frameNumber: Int, timeSinceLastAnalysis: TimeInterval)`

Determines if this assistant should analyze the given frame
- Parameters:
- frameNumber: The sequential frame number
- timeSinceLastAnalysis: Time elapsed since the last analysis
- Returns: True if this frame should be analyzed

### `analyze(frame: CapturedFrame)`

Analyze a captured frame
- Parameter frame: The captured frame to analyze
- Returns: Analysis result, or nil if analysis should be skipped

### `handleResult(_ result: AssistantResult, sendEvent: @escaping @Sendable (String, [String: Any]) -> Void)`

Handle the analysis result (notifications, events, etc.)
- Parameters:
- result: The analysis result to handle
- sendEvent: Callback to send events to Flutter

### `onAppSwitch(newApp: String)`

Called when the active application changes
- Parameter newApp: Name of the newly active application

### `onContextSwitch(departingFrame: CapturedFrame?, newApp: String, newWindowTitle: String?)`

Called when the user switches context (app or window title change).
The departing frame is the last frame captured before the switch.
- Parameters:
- departingFrame: The last captured frame from the context being left (nil if none available)
- newApp: Name of the newly active application
- newWindowTitle: Title of the new window (if available)

### `clearPendingWork()`

Clear any pending work (e.g., queued frames)

### `stop()`

Stop the assistant and clean up resources

## extension `ProactiveAssistant`

Extension with default implementations

### `shouldAnalyze(frameNumber: Int, timeSinceLastAnalysis: TimeInterval)`

Default: analyze every frame

### `onAppSwitch(newApp: String)`

Default: no-op for app switch

### `onContextSwitch(departingFrame: CapturedFrame?, newApp: String, newWindowTitle: String?)`

Default: no-op for context switch

### `clearPendingWork()`

Default: no-op for clearing pending work
