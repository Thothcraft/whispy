# `RealtimeHubSettings.swift`

<small>`FloatingControlBar/RealtimeHubSettings.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubSettings.swift)</small>

## enum `RealtimeHubProvider : String, Sendable, Equatable`

## class `RealtimeHubSettings`

### `isVoiceModelChoice(_ candidate: RealtimeHubProvider)`

Whether `candidate` is a provider the user actually picked for voice.

`.auto` is the default and is not a pick. It resolves through `AutoModelSelector`
(and falls back to Gemini Live), so treating it as a choice would spend a stored
Gemini key on behalf of every user who never opened Advanced → Voice Model — a
provider they never chose, selected by a benchmark rather than by them. Only an
explicit selection unlocks a key that the Developer Keys provider does not already
cover; `.auto` keeps the older, stricter rule.
