# `LocalAgentAPIServer.swift`

<small>`LocalAgentAPIServer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalAgentAPIServer.swift)</small>

## enum `LocalAgentAPIError : LocalizedError`

## enum `LocalAgentAPISettings`

## struct `LocalAgentTool : @unchecked Sendable`

## enum `LoopbackHTTPParsing`

Shared parsing for the `Content-Length` header of the loopback HTTP servers
(LocalAgentAPIServer + DesktopAutomationBridge). Both slice the body with
`data.index(bodyStart, offsetBy: contentLength)`, which traps on a negative
length, and add `contentLength` to a distance, which overflows on a huge one.
Since both servers parse before authenticating, a malformed length from any
local process would otherwise crash the whole app. Fail closed instead.

## class `LocalAgentAPIServer : @unchecked Sendable`

### `startIfNeeded()`
