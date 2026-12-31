# `ScreenActivitySyncService.swift`

<small>`ScreenActivitySyncService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ScreenActivitySyncService.swift)</small>

## struct `ScreenActivitySyncCandidate : @unchecked Sendable`

## enum `ScreenActivitySyncState : Int`

## enum `ScreenActivityLosslessSyncFeature`

## actor `ScreenActivitySyncService`

Syncs screenshot metadata + embeddings from the local GRDB database
to the backend API (`POST /v1/screen-activity/sync`), which stores them
in Firestore + Pinecone so the normal Flutter chat can answer screen
activity questions.

The lossless path uses durable per-row delivery state and treats embeddings as an optional,
later projection. The legacy cursor remains only as the flag-off rollback path.

### `start(initialDelay: TimeInterval = 0)`

Start the sync loop. Call after auth is established and database is ready.

### `stop(logStopped: Bool = true)`

Stop the sync loop.

### `flushMeetingWindow(_ interval: DateInterval, deadline: Date)`

Push a just-finished meeting's OCR text now, before its notes are written.

The periodic lossless path holds a row until its five-minute bucket has closed plus five
minutes of slack (fifteen without an embedding), so at finalization the backend's screen-text
digest is missing the last ten to twenty minutes of the call — usually where the decisions
are. This closes the meeting's own rows early: one winner per `(app, window, bucket)` inside
the meeting interval, shipped text-first like any other winner. Rows of the same bucket
captured after the meeting ended stay pending and may later ship one more winner for that
bucket; that bounded extra document is the price of notes that see the end of the call.
Legacy (cursor) sync is left alone. Best effort: every failure leaves the periodic path to it.

## enum `MeetingFlushResult : Equatable`

Result of one meeting flush, for the caller's log and for tests.
