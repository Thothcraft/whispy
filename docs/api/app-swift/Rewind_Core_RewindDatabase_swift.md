# `RewindDatabase.swift`

<small>`Rewind/Core/RewindDatabase.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindDatabase.swift)</small>

## actor `RewindDatabase`

Actor-based database manager for Rewind screenshots

### `getDatabaseQueue()`

Get the database pool for other storage actors

### `poolGeneration()`

Monotonic epoch of the current `dbQueue`. Bumped on every close and every
pool (re)open, so a storage actor that cached a pool can detect a swap
(corruption/maintenance recovery replaces the pool) and drop its stale
reference instead of reading/writing a closed or unlinked file.

### `getDatabaseQueueWithGeneration() -> (pool: DatabasePool?, generation: Int)`

Atomically read the current pool and its epoch together, so a caching
storage actor stores a consistent (pool, generation) pair.

### `reportQueryError(_ error: Error)`

Report a query error from a storage actor or subsystem.
Tracks consecutive SQLITE_IOERR/CORRUPT errors. When the threshold is reached,
closes the database so the next initialize() call triggers recovery.

### `reportQuerySuccess()`

Report a successful query, resetting the runtime error counter.

### `retargetEffectiveOwner(to userId: String?)`

Close the old effective owner's pool and configure the next owner.

Production calls this only from `RuntimeOwnerIdentity` while the
exclusive effective-owner transition reservation is held. Opening is
intentionally lazy, but after this method returns no caller can obtain a
pool for the previous owner.

### `configure(userId: String?)`

Direct configuration remains available to storage-isolation tests and
legacy callers, but it now has the same close-before-retarget semantics
as the production effective-owner boundary.

### `close()`

Close the database, allowing re-initialization for a different user.

### `switchUser(to userId: String?)`

Switch to a different user's database.

### `hadUncleanShutdown()`

Check if the previous session ended with an unclean shutdown (crash, force quit, etc.)

Order-independent: whoever observes first latches the verdict for the whole
process, and `performInitialization()` latches it before it writes this
session's own running flag. A later caller therefore reads the previous
session's state, not this one's.

### `initialize()`

Initialize the database with migrations.
If the DB is already open for the correct user, returns immediately.
If the DB is open for a different user (e.g., "anonymous" before configure was called),
closes it and reopens for the configured user.

### `reduceOCRDataPrecisionIfNeeded()`

Reduce ocrDataJson float precision from 16 to 3 decimal places (~31% size saving)
Runs once in background at startup; safe to interrupt and resume.

### `replaceScreenshotsForVideoChunk(path: String, screenshots: [Screenshot])`

### `updateOCRText(id: Int64, ocrText: String)`

Update OCR text for a screenshot (legacy - without bounding boxes)

### `updateOCRResult(id: Int64, ocrResult: OCRResult)`

Update OCR result with bounding boxes for a screenshot

### `getPendingOCRScreenshots(limit: Int = 10)`

Get screenshots pending OCR processing

### `getBatterySkippedScreenshots(limit: Int = 10)`

Get screenshots that were skipped due to battery and need OCR backfill

### `clearSkippedForBattery(id: Int64)`

Clear skippedForBattery flag for a screenshot that can't be processed (e.g. missing file)

### `getScreenshot(id: Int64)`

Get screenshot by ID

### `getScreenshots(from startDate: Date, to endDate: Date, limit: Int = 100)`

Get screenshots for a date range

### `capturedDayStarts(calendar: Calendar = .current, ceiling: Int = capturedDayCeiling)`

Every local day that actually holds capture, newest first.

**This is how Rewind knows how far back it goes.** The page shows one day at a time, so
without this the only way to reach an older day is to guess dates in a calendar that gives no
hint which of them hold anything — and the days that hold capture are not the days that hold
conversations, because a day spent entirely at the keyboard says nothing.

It is a walk rather than a `GROUP BY date(timestamp)`: grouping reads the timestamp of every
frame in the database (hundreds of thousands of rows on a long capture history), whereas each
step here is a single index seek for the newest capture at or before the cursor. One seek per
day that exists, none for the days that do not — so the cost is the number of days you have
used the computer, not the number of frames.

Returns local start-of-day instants. Bucketing in SQL would be wrong: GRDB stores `Date` as a
UTC string, so `date(timestamp)` puts the user's evening on the following day for most of the
world, and only `Calendar` gets a day with a DST transition in it right.

### `getRecentScreenshots(limit: Int = 50)`

Get recent screenshots

### `getUniqueAppNames()`

Get all unique app names

### `deleteScreenshotsOlderThan(_ date: Date)`

Delete screenshots older than the specified date

### `deleteScreenshot(id: Int64)`

Delete a specific screenshot

### `getScreenshotCount()`

Get total screenshot count

### `getStats() throws -> (total: Int, indexed: Int, oldestDate: Date?, newestDate: Date?)`

Get database statistics

### `deleteScreenshotsFromVideoChunk(videoChunkPath: String)`

Delete all screenshots from a corrupted video chunk
Returns the number of deleted records

## struct `DeleteResult`

Result of bulk screenshot deletion (for cleanup)

## struct `SingleDeleteResult`

Result of single screenshot deletion
