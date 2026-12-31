# `WALService.swift`

<small>`WAL/WALService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/WAL/WALService.swift)</small>

## enum `WALPersistenceState : Equatable`

## class `WALService : ObservableObject`

### `setWalsForTesting(_ entries: [WALEntry])`

### `uploadWalToCloudForTesting(_ wal: WALEntry)`

### `flushToDiskForTesting()`

### `waitForWalMetadataWritesForTesting()`

### `createWalFromCurrentFramesForTesting()`

### `waitForFrameWriteForTesting()`

### `saveWals()`

Save WALs to disk with backup (file I/O runs on background thread)

### `startRecording(device: String, codec: String)`

Start recording frames from a device

### `addFrame(_ frame: Data, synced: Bool = false)`

Add a frame to the current recording

### `stopRecording()`

Stop recording and create final WAL

### `removeSdCardWalIfEmpty(walId: String)`

Remove a just-created SD-card WAL that never received any data (a failed
or aborted sync). `createSdCardWal` reserves a `.miss` entry before the
download starts; leaving it after a failure permanently inflates the
persisted "pending" count. A WAL that downloaded frames has a `filePath`
(set by `writeFramesToDiskAndWait`) and is kept.

### `updateWalWithDownloadedData(walId: String, downloadedBytes: Int, frames: [Data])`

Update WAL with downloaded data.

`async` because the frame write is awaited off-main: the SD-card sync
callers are `@MainActor`, so blocking here froze the UI for the duration
of a large download's disk write.

### `syncToCloud()`

Sync all pending WALs to cloud

### `cleanupOldWals(olderThanDays: Int = 7)`

Remove synced WALs older than `olderThanDays` and delete their on-disk audio.
Runs at the end of each `syncToCloud` pass; uses the injected clock so the
retention window is deterministic in tests.

### `getWal(id: String)`

Get WAL by ID

### `getWalFilePath(_ wal: WALEntry)`

Get file path for a WAL

## struct `FrameRecoveryRecord : Codable, @unchecked Sendable`

## struct `FramePersistenceRequest : @unchecked Sendable`

## enum `MetadataWriteMode : Equatable, Sendable`

## enum `WALError : LocalizedError`

## Functions

### `markValidatedBackupLoaded()`

### `writeMode()`

### `markPrimaryWriteSucceeded()`
