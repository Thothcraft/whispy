# `APIClient+MemoryDelete.swift`

<small>`Services/APIClient/APIClient+MemoryDelete.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+MemoryDelete.swift)</small>

## extension `APIClient`

### `deleteMemory(id: String)`

Deletes a memory by ID.

A 404 completes normally. The caller asked for this memory to be gone, and the
backend reporting it absent already satisfies that — delete is idempotent in
intent, so "it is not here" is the requested end state, not a failure.

This is load-bearing rather than defensive. The desktop cache routinely outlives
the backend row: orphaned rows whose memory was deleted on another device answer
404 on delete, and treating that as an error made the caller restore the row it
had just removed — so the memory could never be cleared from this device at all.

A 409 is different: it is the backend's account-wide destructive-operation gate
(`account_gate_busy`, mapped by `account_gate_busy_http_exception`) asking for a
short backoff while it finishes a retention cleanup. The response carries a
`Retry-After` header; the generic `delete` helper discards response headers, so
this method owns its request path and preserves the header in the thrown error
for the caller's deferred retry.
