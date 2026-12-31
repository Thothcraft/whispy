# `ProactiveModels.swift`

<small>`Rewind/Core/ProactiveModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/ProactiveModels.swift)</small>

## enum `ExtractionType : String, Codable, CaseIterable`

Types of proactive extractions

## struct `ProactiveExtractionRecord : Codable, FetchableRecord, PersistableRecord, Identifiable`

Database record for memories, tasks, and advice extracted from screenshots

## struct `TaskDedupLogRecord : Codable, FetchableRecord, PersistableRecord, Identifiable`

Database record for AI-driven task deduplication deletions

## extension `Screenshot`

## struct `ExtractionWithScreenshot`

Combined extraction and screenshot data for UI display

## extension `ProactiveExtractionRecord : TableDocumented`
