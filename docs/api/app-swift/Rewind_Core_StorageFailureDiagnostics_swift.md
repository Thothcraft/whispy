# `StorageFailureDiagnostics.swift`

<small>`Rewind/Core/StorageFailureDiagnostics.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/StorageFailureDiagnostics.swift)</small>

## enum `StorageFailureDiagnostics`

Produces the bounded storage context attached to Rewind durability failures.
It deliberately projects only volume/file measurements and SQLite/POSIX codes;
filesystem paths and error descriptions remain local-only.
