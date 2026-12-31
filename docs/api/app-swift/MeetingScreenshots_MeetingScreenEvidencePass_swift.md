# `MeetingScreenEvidencePass.swift`

<small>`MeetingScreenshots/MeetingScreenEvidencePass.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MeetingScreenshots/MeetingScreenEvidencePass.swift)</small>

## struct `MeetingScreenEvidencePass : Sendable`

### `afterCreation(conversation: ServerConversation)`

After `/from-segments` has already written the notes: adjudicate so screenshots exist on
every surface. Unbounded on purpose — nothing waits for it.

## enum `Outcome : Equatable, Sendable`

## struct `Fallback : Equatable, Sendable`

A degraded fail-open path taken before notes (`fallback-telemetry.md`): notes proceed without
the evidence and the post-finalization retry takes over. Bounded labels only.

## Functions

### `resume(_ value: T)`
