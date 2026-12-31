# `MeetingBoundaryEvidence.swift`

<small>`CaptureRefactor/MeetingBoundaryEvidence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/CaptureRefactor/MeetingBoundaryEvidence.swift)</small>

## struct `DesktopBoundarySignal : Encodable, Equatable, Sendable`

Evidence is additive: local rotation still runs through MeetingConversationBoundaryPolicy.

### `encode(to encoder: Encoder)`

## enum `CodingKeys : String, CodingKey`

## struct `MeetingBoundaryEvidence`

## extension `APIClient`

### `sendBoundaryEvidence(_ signals: [DesktopBoundarySignal], authorization: RuntimeOwnerAuthorizationSnapshot)`

## extension `AppState`

### `reportMeetingBoundaryEvidence(active: Bool, callChanged: Bool)`
