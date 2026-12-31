# `RewindRepository.swift`

<small>`Rewind/Core/RewindRepository.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindRepository.swift)</small>

## struct `RewindDatabasePoolSnapshot : @unchecked Sendable`

## struct `RewindDatabasePoolSource : Sendable`

## actor `RewindRepository`

Shared database lifecycle owner for actors backed by the Rewind database.

Domain repositories keep their queries and errors. This actor owns the
replaceable `DatabasePool` reference, validates its generation before every
hand-off, and reopens the database after an owner switch or recovery.

### `databasePool()`

### `invalidate()`

## struct `RewindFTSDefinition : Sendable`

Definition of an external-content FTS5 projection and its repair contract.
Identifiers are code-owned constants; user input never reaches this type.

### `matchesRepairableError(_ error: Error)`

Keep classification narrow so unrelated write or constraint failures are
never hidden by a repair retry.

### `install(in database: Database, populateExistingRows: Bool)`

### `recreate(in database: Database)`
