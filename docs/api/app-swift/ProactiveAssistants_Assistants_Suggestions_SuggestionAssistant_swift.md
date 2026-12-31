# `SuggestionAssistant.swift`

<small>`ProactiveAssistants/Assistants/Suggestions/SuggestionAssistant.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/Suggestions/SuggestionAssistant.swift)</small>

## actor `SuggestionAssistant : ProactiveAssistant`

Live proactive suggestions.

Unlike `InsightAssistant`, which polls on a 600s timer regardless of what the user is
doing, this assistant is purely event-driven: it evaluates only when the user lands in
a new context and has settled there. An idle user costs nothing, which is the cost
contract established by `4584c0a9` ("no notifications → no screen analysis").

It is also grounded. Before judging, it assembles what Omi already knows — memories,
open commitments — so a suggestion can carry information that is not already on the
user's screen. That is the difference between a card worth reading and the ~25%
click-through that got the old surface switched off by default in `48239de8`.

### `onContextSwitch(departingFrame: CapturedFrame?, newApp: String, newWindowTitle: String?)`

### `shouldAnalyze(frameNumber: Int, timeSinceLastAnalysis: TimeInterval)`

Every branch here is mechanical. No model call happens until all of them pass, which
is what makes the cost contract testable.

### `analyze(frame: CapturedFrame)`

### `handleResult(_ result: AssistantResult, sendEvent: @escaping @Sendable (String, [String: Any]) -> Void)`

### `clearPendingWork()`

### `stop()`
