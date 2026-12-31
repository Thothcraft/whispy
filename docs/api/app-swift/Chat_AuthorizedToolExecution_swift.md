# `AuthorizedToolExecution.swift`

<small>`Chat/AuthorizedToolExecution.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AuthorizedToolExecution.swift)</small>

## enum `AuthorizedRealtimeToolExecutionResult : Equatable, Sendable`

## struct `AuthorizedToolExecution : @unchecked Sendable`

A kernel-authorized physical tool command.

Authorization state never lives in Swift. The kernel persists and validates
the single-use invocation before emitting this immutable command; Swift only
validates the physical execution envelope and generated executor boundary.

### `requiredString(_ key: String)`

## enum `EffectClass : String, Sendable`

## enum `RetryPolicy : String, Sendable`

## enum `PolicyRecovery : String, Sendable`

## enum `Rejection : Error, Equatable, Sendable`
