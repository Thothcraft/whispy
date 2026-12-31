# `FileIndexerService.swift`

<small>`FileIndexing/FileIndexerService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FileIndexing/FileIndexerService.swift)</small>

## actor `FileIndexerService`

### `invalidateCache()`

### `getIndexedFileCount()`

Returns the total number of indexed files in the database

### `runOnboardingPipeline()`

Main entry point: scan files → post notification → chat AI does the analysis

### `backgroundRescan(fullDiskAccessGranted: Bool = true)`

Incremental background re-scan of the standard folders.
Updates metadata for existing files and adds new ones.

- Parameter fullDiskAccessGranted: Automatic callers probe and pass the real
answer; without it the TCC-protected roots (Documents/Desktop/Downloads) are
skipped so a background scan never raises a per-folder consent sheet. Pass
`true` for explicit user-initiated rescans, which may scan everything.

### `generateFileSummary()`

Generate a compact text summary of the indexed files for AI analysis

## enum `FileIndexerError : LocalizedError`
