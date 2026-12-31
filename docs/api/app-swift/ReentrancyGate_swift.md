# `ReentrancyGate.swift`

<small>`ReentrancyGate.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ReentrancyGate.swift)</small>

## class `ReentrancyGate`

### `tryEnter()`

Attempts to enter the critical section.
- Returns: `true` if the caller acquired the gate (must call `exit()` when done),
`false` if another operation is already in-flight (caller must **not** call `exit()`).

### `exit()`

Releases the gate. **Caller contract:** only call this after a matching
`tryEnter()` returned `true`. Calling `exit()` without ownership will
reopen the gate while another caller is still inside the critical section.
