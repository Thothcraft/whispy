# `Logger.swift`

<small>`Logger.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Logger.swift)</small>

## enum `OmiLogPathResolver`

## enum `OmiLogFileAppender`

Appends to a file using Foundation's throwing APIs. Legacy `FileHandle.write(_:)`
raises an Objective-C exception for I/O failures, which aborts a Swift process.

## class `OmiLogFileFailureReporter : @unchecked Sendable`

Bounds diagnostics when every file write fails (for example, on a full disk).
Instances are confined to the serial log queue.

### `report(_ error: Error)`

## class `PerfTimer`

Timer for measuring operation duration

### `stop()`

### `checkpoint(_ label: String)`

Log intermediate checkpoint without stopping

## struct `DesktopErrorDiagnosticContext : Sendable`

Bounded, non-PII fields that may accompany a shared `logError` diagnostic.
Callers must construct these from enums, booleans, and numeric measurements;
paths, exception messages, identifiers, and user content do not belong here.
`Sendable` because these are produced on whichever actor detected the
failure and consumed on another (`AgentRuntimeProcess` -> `@MainActor`
ChatProvider). The element type is `any Sendable` rather than `Any` so the
compiler enforces the scalar-only contract above at every construction site.

## Functions

### `omiLogFilePath()`

The on-disk app-log path for the current build. Single source of truth for
the log location so callers (feedback export, diagnostics bundle) don't
re-derive it. Owner-only permissions are enforced by `ensureLogFileOwnerOnly`.

### `omiLogLaunchID()`

### `ensureLogFileOwnerOnly(atPath path: String)`

### `ensureLogDirectoryOwnerOnly(atPath path: String)`

### `logPerf(_ message: String, duration: Double? = nil, cpu: Bool = false)`

Log a performance event with timing info - writes to omi.log with [perf] tag

### `logSync(_ message: String)`

Write to log file synchronously — guaranteed to persist even if the app terminates immediately after.
Use sparingly (blocks the calling thread); prefer `log()` for normal logging.

### `log(_ message: String)`

Write to log file and stdout

### `isNonActionableTransient(_ error: Error?)`

Network/IO error codes that are transient and not actionable as error reports:
offline, timeouts, dropped connections, cancellations. These dominate event
volume (timeouts, "no internet", socket resets) without indicating an app bug.
We still write them to the local log + breadcrumbs for debugging context.
