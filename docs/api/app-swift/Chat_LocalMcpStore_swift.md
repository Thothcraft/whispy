# `LocalMcpStore.swift`

<small>`Chat/LocalMcpStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/LocalMcpStore.swift)</small>

## extension `Notification .Name`

## enum `LocalMcpStore`

Local MCP servers at `~/.omi/mcp.json`, in the standard client format:
`{"mcpServers": {"<name>": {"command", "args", "env"} | {"url", ...}}}`.
Hand-edits are respected: reads and writes go through read-modify-write on
the raw JSON so entries this UI does not understand survive untouched.

## struct `Entry : Identifiable, Equatable, Sendable`

## class `UserMcpRuntimeRefresh`

### `changeDetected()`

A `.omiUserMcpDidChange` notification arrived. Coalesces while a debounced
cycle is already in flight; the in-flight cycle picks the change up.

### `awaitDebouncedCycleForTesting()`

Test seam: awaits the debounced cycle so tests observe its outcome
deterministically instead of sleeping on the wall clock.

### `applyAtTurnBoundary()`

Turn-boundary retry, called from the bridge-readiness check before a turn
issues any runtime work. Not gated on the send lock the way the idle path
is: at this point the caller's turn has produced no requests, and the
runtime's restart still refuses if some other surface's requests are
active.
