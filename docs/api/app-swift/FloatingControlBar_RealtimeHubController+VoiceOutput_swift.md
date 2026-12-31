# `RealtimeHubController+VoiceOutput.swift`

<small>`FloatingControlBar/RealtimeHubController+VoiceOutput.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubController+VoiceOutput.swift)</small>

## extension `RealtimeHubController`

### `makePCMPlayer()`

### `takeOverVoiceOutputForAuthoritativeLocalResult()`

A verified, fail-closed screen result supersedes provider narration for
this turn. Keep physical preemption and reducer lease release together so
that local error can acquire its own deterministic lease.

### `prepareVoiceOutputForDeterministicSlowToolAcknowledgement()`

Slow-tool acknowledgements replace any speculative provider wait-line.
The admitted tool identity selects the canned phrase; transcript text is
never inspected here. Filler already has a dedicated yielding policy.

### `acquireVoiceOutput(_ lane: VoiceOutputLane, reason: String)`

### `releaseVoiceOutputIfActive(_ lane: VoiceOutputLane)`

### `stopNativePlayback(lease: VoiceOutputLease)`
