# `AgentRuntimeJournalContracts.swift`

<small>`Chat/AgentRuntimeJournalContracts.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentRuntimeJournalContracts.swift)</small>

## struct `RuntimeJSONPayloadBox : @unchecked Sendable`

Sendable carrier for `[String: Any]` JSON payloads that must cross actor or
isolation boundaries. The dictionary is parsed once and treated as immutable
thereafter, so unchecked Sendable conformance is safe.

## struct `AgentRuntimeJournalTimeoutPolicy`

Journal writes use SQLite `BEGIN IMMEDIATE`, whose configured busy window is
five seconds. Keep the client deadline strictly beyond that database window
so a successful commit still has time to traverse the JSONL IPC boundary.
