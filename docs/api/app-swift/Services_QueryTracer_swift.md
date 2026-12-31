# `QueryTracer.swift`

<small>`Services/QueryTracer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/QueryTracer.swift)</small>

## enum `QueryInputMode : String, Codable, Sendable`

## struct `TraceSpan : Codable, Sendable`

## struct `TraceFlaggedGap : Codable, Sendable`

## struct `TraceLLMRequest : Codable, Sendable`

## struct `TraceToolExecution : Codable, Sendable`

## struct `QueryTrace : Codable, Sendable`

## enum `CodingKeys : String, CodingKey`

## enum `QueryTracerContext`

## extension `ContinuousClock .Instant.Duration`

## class `QueryTracer : @unchecked Sendable`

### `updateQuery(_ query: String)`

### `begin(_ name: String, metadata: [String: String]? = nil)`

### `end(_ name: String, metadata: [String: String]? = nil)`

### `mark(_ name: String, metadata: [String: String] = [:])`

Record a zero-duration span that just marks a stage as skipped (with optional
extra metadata). Collapses the `begin(…"skipped")`/`end` pair used at skip sites.

### `markTTFT()`

### `captureResponse(text: String)`

Capture the final response text.

### `captureToolExecution(toolUseId: String?, name: String, input: String, output: String, durationMs: Int64? = nil)`

Capture a tool call execution (name, input, output, duration).

### `toolNameForTrace(_ name: String)`

### `convert(_ b: BuiltSpan, gapBefore: Int64?)`
