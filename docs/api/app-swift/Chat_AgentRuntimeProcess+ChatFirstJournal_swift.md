# `AgentRuntimeProcess+ChatFirstJournal.swift`

<small>`Chat/AgentRuntimeProcess+ChatFirstJournal.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentRuntimeProcess+ChatFirstJournal.swift)</small>

## extension `AgentRuntimeProcess`

Capability-scoped main-Chat journal operations. The kernel remains the sole
journal writer; this extension validates the Swift boundary and projects the
kernel receipts through the existing runtime actor.

### `handleChatFirstDeferralDelivery(_ message: RuntimeMessage)`

## struct `ChatFirstHarnessExecutorReceipt : Equatable, Sendable`

Shape-only receipt from the local/offline E2E path that dispatches the
actual Chat-first block tool through the normal authorized-tool channel.

## struct `JournalOperationResult : Sendable`

## struct `QuestionInteractionReply : Sendable`

## struct `ChatFirstIntentsMaterialization : Sendable`
