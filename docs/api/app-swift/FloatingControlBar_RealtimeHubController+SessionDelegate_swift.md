# `RealtimeHubController+SessionDelegate.swift`

<small>`FloatingControlBar/RealtimeHubController+SessionDelegate.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubController+SessionDelegate.swift)</small>

## extension `RealtimeHubController`

### `isCurrentSession(_ source: RealtimeHubSession)`

### `list(_ items: [TaskActionItem])`

### `hubDidOpenInputWindow(source: RealtimeHubSession)`

### `hubDidConnect(source: RealtimeHubSession)`

### `hubDidFinishTurn(identity: RealtimeHubEventIdentity?, source: RealtimeHubSession)`

### `toolCallKey(callId: String, name: String, turnEpoch: Int)`

### `clearRealtimeToolTracking()`

### `coordinatorOpenLoopsIsEmpty(_ raw: String)`

### `hubDidError(_ failure: RealtimeHubTransportFailure, source: RealtimeHubSession)`

### `terminateActiveHubTurn(_ activeTurn: VoiceTurn?)`

A warm background socket must never terminate a Deepgram/Omni fallback
turn. The reducer deduplicates repeated terminal events, keeping the UI in
a single actionable terminal projection when transport callbacks race.

### `exitVoiceUI(clearResponseGlow: Bool = false)`

Return the floating bar from its PTT voice state to compact after a hub turn.

### `clearResponseGlowIfRealtimeAudioIdle()`
