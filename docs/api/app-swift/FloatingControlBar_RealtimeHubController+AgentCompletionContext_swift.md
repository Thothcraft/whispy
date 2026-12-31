# `RealtimeHubController+AgentCompletionContext.swift`

<small>`FloatingControlBar/RealtimeHubController+AgentCompletionContext.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubController+AgentCompletionContext.swift)</small>

## extension `RealtimeHubController`

Seam for `AgentCompletionVoiceDelivery`: lets completed background-agent
results reach the live voice conversation as silent context, without
touching the voice turn coordinator's output authority.

### `injectBackgroundAgentCompletionContext(_ text: String)`

Adds background reference material only when the provider has a role that
cannot be confused with user speech. Callers distinguish retryable transport
failure from a provider that intentionally does not support mid-session context.

### `injectTrustedTurnInstruction(_ text: String)`

Trusted turn instruction — not quoted card body. Callers must not wrap
this in `NotchCardVoiceDelivery.contextBlock`. OpenAI applies it as
per-turn `response.create` `instructions`; Gemini sends it inside the
activity window. The controller keeps a copy so a replacement session
can be armed before `beginInputTurn` (the inject often hits the old
idle socket, which is then discarded).

### `clearTrustedTurnInstruction()`
