# `DesktopAutomationBridge.swift`

<small>`DesktopAutomationBridge.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/DesktopAutomationBridge.swift)</small>

## enum `DesktopAutomationLaunchOptions`

## struct `DesktopAutomationSnapshot : Codable, Sendable`

## struct `DesktopAutomationOpenConversationRequest : Codable`

## struct `DesktopAutomationVisualExportRequest : Codable`

## struct `DesktopAutomationVisualExportResult : Codable`

## struct `DesktopAutomationExecuteExportRequest : Codable`

## struct `DesktopAutomationOpenImportRequest : Codable`

## struct `DesktopAutomationActionDescriptor : Codable`

Describes a semantic action exposed over `GET /actions` so an agent can discover
what it can drive without inspecting the UI tree.

## struct `DesktopAutomationActionResult : Codable`

Returned by `POST /action`: what ran, any handler detail, and the resulting state.

## struct `DesktopAutomationCapabilities : Codable`

## struct `DesktopAutomationRouteTrace : Codable`

## enum `DesktopAutomationActionError : LocalizedError`

## enum `DesktopAutomationRevisionComparator`

## class `DesktopAutomationStateStore`

### `update(_ snapshot: DesktopAutomationSnapshot)`

### `updateLiveFields(_ update: (inout DesktopAutomationSnapshot) -> Void)`

### `current()`

## actor `DesktopAutomationTraceStore`

### `record(method: String, path: String, statusCode: Int, durationMs: Double)`

### `recent(limit: Int = 50)`

### `clear()`

## class `DesktopAutomationActionRegistry`

### `unregister(_ name: String)`

### `descriptors()`

### `registerBuiltins()`

Register the always-available actions that don't need any view's `@State` —
they post the same notifications / hit the same services as the real controls,
so they exercise the genuine code paths. Idempotent.

### `object(_ raw: String)`

## class `DesktopAutomationBridge : @unchecked Sendable`

### `startIfNeeded()`

### `response(for request: DesktopAutomationHTTPRequest)`

Internal executable route seam used by both the loopback listener and
behavioral tests. Keeping auth, dispatch, and JSON encoding on this path
prevents tests from validating a parallel fake router.

## struct `ExecResult : Codable`

## struct `OpenResult : Codable`

## struct `OpenResult : Codable`

## struct `RemovedRoute : Codable`

## struct `DesktopAutomationHTTPRequest`

## struct `DesktopAutomationHTTPResponse`

### `serializedHTTP1Data()`

## extension `JSONEncoder`

## Functions

### `resume(_ value: sending T?)`

### `liveAutomationSnapshot()`

### `cachedAutomationSnapshot()`

### `boolParam(_ raw: String?, default fallback: Bool)`

Coerce a string param ("true"/"1"/"yes") into a Bool, falling back when absent.
