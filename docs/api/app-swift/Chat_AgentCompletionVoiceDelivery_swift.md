# `AgentCompletionVoiceDelivery.swift`

<small>`Chat/AgentCompletionVoiceDelivery.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentCompletionVoiceDelivery.swift)</small>

## class `AgentCompletionVoiceDelivery`

### `start()`

Idempotent; called once from app launch.

### `voiceSessionDidConnect()`

A newly connected voice session drains completions that finished while no
session was live (their checkpoint was deliberately left unadvanced). Inert
until `start()` so the realtime hub's `hubDidConnect` hook never drives the
unstarted shared instance into the agent runtime during tests.

### `voiceSessionDidOpenInputWindow()`

A warm session opened an input window (Gemini `activityStart`) and can now
accept injected context. Same capability signal as `voiceSessionDidConnect`:
retry a completion that `sendBackgroundAgentContext` refused while the
session was connected-but-idle (its checkpoint is still unadvanced).

### `observe(_ projections: [String: AgentRunProjection])`

## struct `Delta`
