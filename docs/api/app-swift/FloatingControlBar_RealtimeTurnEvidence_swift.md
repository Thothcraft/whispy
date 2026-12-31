# `RealtimeTurnEvidence.swift`

<small>`FloatingControlBar/RealtimeTurnEvidence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeTurnEvidence.swift)</small>

## class `RealtimeTurnEvidenceLedger`

### `markEvidencePersisted(key: Key)`

### `markPersistenceFailed(key: Key)`

### `entry(for key: Key)`

### `key(turnID: VoiceTurnID, continuityKey: String)`

### `evidence(for key: Key)`

### `markTerminal(key: Key, allowsLateEvidence: Bool = false)`

### `finishTerminal(key: Key, allowsLateEvidence: Bool)`

### `markPersistenceFence(key: Key)`

### `revoke(ownerID: String)`

### `revokeAll()`

## enum `CaptureState : Equatable, Sendable`

## struct `Key : Hashable, Sendable`

## struct `Entry : Equatable, Sendable`

## enum `RealtimeTurnEvidenceTerminalPolicy`

Native evidence retirement at a voice-turn terminal. Late OCR is only kept
when a journal write is still allowed to finish; otherwise the reservation
must release its ledger slot at this boundary.
