# `ChatQueryTelemetry.swift`

<small>`Chat/ChatQueryTelemetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatQueryTelemetry.swift)</small>

## enum `ChatQueryErrorClass : String, Equatable, Sendable`

### `fallbackErrorCode(watchdogFired: Bool)`

Bounded `error_code` for failures that reach analytics without a
`ChatQueryErrorDetail`. Only the bridge catch path in `ChatProvider`
supplies a detail, so without this every other terminal — timeouts, tool
stalls, session setup, bridge unavailability — arrives with no code at all
and the event cannot explain itself.

## enum `ChatQueryRootCause : String, Equatable, Sendable`

Closed vocabulary for `chat_agent_error.root_cause`.

## enum `ChatQueryCancellationReason : String, Equatable, Sendable`

## enum `ChatTurnStopReason : Equatable, Sendable`

## enum `ChatQueryFailureDisposition : Equatable, Sendable`

## struct `ChatQueryTelemetryContext : Equatable, Sendable`

## enum `ChatTelemetryDimension`

## struct `ChatQueryCompletionMetrics : Equatable, Sendable`

## struct `ChatQueryErrorDetail : Equatable, Sendable`

Bounded failure detail attached to `chat_agent_error`. All values are
closed vocabularies (enum raw values / daemon taxonomy codes) — never raw
exception text, per the analytics integrity contract.

## enum `ChatQueryTelemetryEvent : Equatable, Sendable`

## struct `ChatQueryAnalyticsPayload`

## extension `ChatQueryTelemetryEvent`

## class `ChatQueryTelemetryAttempt`

### `bindSessionAdapter(_ adapterId: String)`

### `bindBridgeModePreference(_ bridgeMode: String)`

### `complete(metrics: ChatQueryCompletionMetrics)`

## enum `ChatVisibleTurnCompletion`

## Functions

### `recordAgentRuntimeRecoveryDiagnostics(_ error: Error?)`
