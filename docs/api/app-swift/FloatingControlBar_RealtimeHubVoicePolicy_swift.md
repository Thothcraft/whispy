# `RealtimeHubVoicePolicy.swift`

<small>`FloatingControlBar/RealtimeHubVoicePolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubVoicePolicy.swift)</small>

## enum `RealtimeHubVoicePolicy`

One authority for which spoken voice each realtime provider session opens with.

The Gemini lane follows the shared assistant-voice selection (defaulting to
Charon); OpenAI stays pinned to the gpt-realtime family's cedar. Session
builders read from here; a per-call-site string is how the lanes drifted
apart (marin).
