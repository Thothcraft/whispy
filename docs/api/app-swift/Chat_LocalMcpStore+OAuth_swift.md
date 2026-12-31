# `LocalMcpStore+OAuth.swift`

<small>`Chat/LocalMcpStore+OAuth.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/LocalMcpStore+OAuth.swift)</small>

## extension `LocalMcpStore`

Fully local OAuth for remote MCP servers: metadata discovery, dynamic client
registration, PKCE, a loopback redirect listener, code exchange, and refresh.
Tokens live inside the server's entry in ~/.omi/mcp.json under "auth" —
the same trust model as other local MCP clients.

## enum `RemoteAddResult`

## extension `Data`

## class `LoopbackCallbackListener : @unchecked Sendable`

One-shot loopback HTTP listener for the OAuth redirect (RFC 8252 native-app flow).
One-shot loopback HTTP listener for the OAuth redirect.

A plain BSD socket rather than `NWListener`: every `NWListener` configuration — `.tcp` on
`.any`, bare `NWParameters.tcp`, and an explicit loopback `requiredLocalEndpoint` — fails with
EINVAL here, which surfaced as sign-in being impossible. A socket bound to 127.0.0.1:0 is also
the tighter grant: the redirect only ever arrives from this machine.

### `waitForCode(timeoutSeconds: Int)`

### `stop()`

## struct `Callback`
