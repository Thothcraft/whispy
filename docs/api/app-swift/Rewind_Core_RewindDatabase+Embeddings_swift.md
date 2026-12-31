# `RewindDatabase+Embeddings.swift`

<small>`Rewind/Core/RewindDatabase+Embeddings.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindDatabase+Embeddings.swift)</small>

## extension `RewindDatabase`

Screenshot embedding storage: the blobs Rewind's semantic search pass reads, and the backfill
bookkeeping that fills them in for frames captured before embedding existed.

Split out of `RewindDatabase.swift` so the embedding surface can be read on its own; these are
the same actor-isolated methods, reaching the pool through `getDatabaseQueue()` because the
stored property is file-private to the main declaration.

### `updateScreenshotEmbedding(id: Int64, embedding: Data)`

Store embedding BLOB for a screenshot

### `screenshotIDsMissingEmbeddings(_ ids: Set<Int64>)`

Final bounded admission check while the caller holds its per-row reservation.

### `getScreenshotsMissingEmbeddings(limit: Int = 100, olderThan cutoff: Date? = nil, excludingIDs: Set<Int64> = [])`

Get screenshots missing embeddings (for backfill)

### `getCompactedScreenshotsMissingEmbeddings(limit: Int = 100, olderThan cutoff: Date, excludingIDs: Set<Int64> = [])`

Return only the longest OCR row in each completed five-minute (app, window) bucket.
The query is repeatable and idempotent, so a failed batch can be retried without a cursor.
`cutoff` admits a bucket only once the whole bucket has closed — ranking a partially
visible bucket would embed one winner now and a different winner once the rest ages in.
See `ScreenActivitySyncService.bucketEligibilityCutoffEpoch`.

`embedding` is projected into `ranked` even though the caller never reads it: the outer
filter runs against the CTE, not `screenshots`, so omitting it made SQLite reject the
statement at prepare time with `no such column: embedding` — on every call, for every
user, not just when a bucket had a winner. That threw out of `runBackfill`, so no
lossless-compaction account ever backfilled a screen vector. It read as a CI flake
because the desktop Swift phase only runs when a PR touches `desktop/`, so the
intervening green `main` runs had skipped the suite rather than passed it.
Ranking still happens before the filter, which is what keeps the query idempotent:
a bucket's winner is chosen among all its rows and drops out once it has an embedding.

### `getScreenshotEmbeddingBackfillStatus() throws -> (completed: Bool, processedCount: Int)`

Check screenshot embedding backfill status

### `rearmScreenshotEmbeddingBackfillIfNeeded(olderThan cutoff: Date, compacted: Bool = true)`

Re-open a previously completed backfill when compacted, OCR-bearing rows still lack vectors.
This repairs the historical completed=1/processedCount=0 state without scanning or enqueueing
more than one bounded launch will consume.

### `updateScreenshotEmbeddingBackfillStatus(completed: Bool, processedCount: Int)`

Update screenshot embedding backfill progress
