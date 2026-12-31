# `PTTRoutePolicy.swift`

<small>`FloatingControlBar/VoiceTyping/PTTRoutePolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/PTTRoutePolicy.swift)</small>

## enum `PTTRoutePolicy`

Chooses which route a push-to-talk turn takes at key-down.

Split out of `PushToTalkManager` so the decision can be exercised directly:
the manager is a singleton wired to the audio stack, the realtime hub, and
the coordinator, and "what does a turn do with no network" is not a question
that should require any of them to answer.

## enum `Decision : Equatable`
