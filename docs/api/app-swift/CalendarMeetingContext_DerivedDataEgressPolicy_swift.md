# `DerivedDataEgressPolicy.swift`

<small>`CalendarMeetingContext/DerivedDataEgressPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/CalendarMeetingContext/DerivedDataEgressPolicy.swift)</small>

## enum `DerivedDataClass : String, CaseIterable, Sendable`

The complete policy for data derived from local context/proactivity state.

This is deliberately default-deny: a new `DerivedDataClass` has no egress until
its declaration is changed here and a named route is registered below. Today the
sole exception is minimal meeting identity used by server-side summarization.

## enum `DerivedDataEgressRoute : String, CaseIterable, Sendable`

## struct `DerivedDataEgressRequest : Equatable, Sendable`

## enum `DerivedDataEgressDecision : Equatable, Sendable`

## enum `DerivedDataEgressPolicyError : Error, Equatable`

## enum `DerivedDataEgressPolicy`
