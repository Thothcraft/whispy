# `RewindDatabaseRecovery.swift`

<small>`Rewind/Core/RewindDatabaseRecovery.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindDatabaseRecovery.swift)</small>

## enum `RewindSQLiteRecoveryPipeline`

Bounded `sqlite3 <corrupted> .recover | sqlite3 <recovered>` for a corrupted Rewind database.

`.recover` prints the whole database as SQL. Its stdout is wired straight into the
importer's stdin, so no byte of the dump passes through this process: there is no pipe
for us to drain and nothing to hold in memory. (Reading the dump only after
`waitUntilExit()` deadlocked as soon as it outgrew the ~64 KB pipe buffer: `.recover`
blocked on write and never exited.) A deadline terminates both children, and the caller
is resumed from their termination handlers instead of parking a thread in `waitUntilExit()`.

### `closeParentEnds()`

## enum `Outcome : Equatable, Sendable`

## extension `RewindDatabase`

## Functions

### `signal(_ status: Int32)`

### `wait()`
