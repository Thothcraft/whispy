# `AgentContextAdmissionGate.swift`

<small>`Chat/AgentContextAdmissionGate.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentContextAdmissionGate.swift)</small>

## actor `AgentContextAdmissionGate`

Serializes operations that can change or admit the canonical context
projection for one runtime client. Swift actors are reentrant while an
operation awaits the Node runtime, so actor isolation alone does not keep
a context writer from advancing the snapshot between admission attempts.

`AgentClient.Session` routes mutating and admission-adjacent bridge calls
through this gate. Intentionally excluded:
- Read-only journal snapshots (`listJournalTurns`, `listJournalTurnsForControl`)
— they do not advance the canonical context projection and must stay
callable while projection refresh work is in flight (including from
paths that already hold the gate); the gate is not reentrant.
- Runtime lifecycle (`start`, `stop`, `interrupt`, auth-handler wiring) —
process control, not context projection admission.
- Long-running `bridge.query` streaming — only refresh and admission are
serialized; the query stream itself runs outside the gate.

### `cancel()`

### `register(_ continuation: CheckedContinuation<WakeReason, Never>)`

### `isCancelled()`

### `takeContinuation()`
