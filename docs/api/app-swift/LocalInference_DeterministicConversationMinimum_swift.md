# `DeterministicConversationMinimum.swift`

<small>`LocalInference/DeterministicConversationMinimum.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/DeterministicConversationMinimum.swift)</small>

## struct `DeterministicConversationMinimum : Sendable, Equatable, Codable`

Client-side copy of W1 §1.7. Pure: same input, same title; the only clock
is `startedAt`. This is the fail-closed result when no local engine can run.
Overview stays empty — never a fabricated summary that looks like content.

## struct `DeterministicMinimumInput : Sendable, Equatable`
