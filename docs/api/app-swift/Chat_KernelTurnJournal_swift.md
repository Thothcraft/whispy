# `KernelTurnJournal.swift`

<small>`Chat/KernelTurnJournal.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/KernelTurnJournal.swift)</small>

## enum `KernelJournalTurnStatus : String, Sendable`

## struct `KernelJournalTurn : Sendable, Equatable`

Sendable wire projection of one kernel-owned journal row. Structured UI
payloads stay encoded while crossing the runtime actor boundary and are
decoded only on MainActor.

## enum `KernelJournalReplay`

Deterministic replay gate shared by every Swift journal projection. Runtime
notifications can be duplicated or reordered; only a contiguous range may
advance a projection checkpoint.

## struct `KernelJournalTurnWrite : Sendable`

## struct `KernelJournalTurnUpdate : Sendable`

## enum `KernelJournalTerminalDisposition : String, Sendable`

## struct `KernelJournalTurnTerminalization : Sendable`

## struct `KernelJournalRemoteTurn : Sendable`

## extension `KernelJournalTurn`

### `chatMessage()`

## extension `ChatMessage`
