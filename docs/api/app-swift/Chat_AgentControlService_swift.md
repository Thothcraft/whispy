# `AgentControlService.swift`

<small>`Chat/AgentControlService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentControlService.swift)</small>

## class `AgentControlService`

### `executeVoiceTool(name: String, arguments: [String: Any])`

### `missingScopeError(name: String, input: [String: Any])`

Enforces the "agentRef or runId" / "artifactRef or artifactId" preconditions
that were previously expressed as root-level `anyOf` in the provider-facing
tool schemas. Keeping the schemas flat avoids provider compatibility issues
(some Realtime/Gemini environments reject or ignore root composite keywords),
while this guard gives the model a helpful voice message instead of a raw
runtime error when it omits the identifying reference.

### `logDetail(name: String, arguments: [String: Any])`

### `summarizeVoiceResult(name: String, raw: String)`

### `canonicalizeVoiceArguments(name: String, arguments: [String: Any])`

### `unresolvedVoiceHandleError(name: String, arguments: [String: Any])`

### `resolveVoiceHandles(in arguments: [String: Any])`
