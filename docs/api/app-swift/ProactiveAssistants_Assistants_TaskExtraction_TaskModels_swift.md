# `TaskModels.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/TaskModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/TaskModels.swift)</small>

## enum `TaskIntelligenceConfidenceBand : String`

## enum `TaskIntelligenceResolutionCode : String`

## struct `TaskIntelligenceAttributionEvent`

## enum `EventType : String`

## enum `Surface : String`

## enum `TaskSourceCategory : String, Codable, CaseIterable`

High-level category for where a task originated

## enum `TaskSourceSubcategory : String, Codable, CaseIterable`

Subcategory for task source — flat enum, each belongs to one or more categories

## struct `TaskSourceClassification : Equatable`

Holds a validated category + subcategory pair

## enum `TaskPriority : String, Codable, Sendable`

## enum `TaskClassification : String, Codable, CaseIterable`

Task category for classification

## struct `ExtractedTask : Codable, Sendable`

### `toDictionary()`

Convert to dictionary for Flutter

## enum `CodingKeys : String, CodingKey`

## struct `TaskExtractionResult : Codable, AssistantResult`

### `toDictionary()`

Convert to dictionary for Flutter

## enum `CodingKeys : String, CodingKey`

## struct `TaskExtractionContext`

Context injected into the extraction prompt for deduplication

## struct `TaskSearchResult : Codable, Sendable`

Result from vector/FTS search during tool-calling extraction

## enum `CodingKeys : String, CodingKey`

## struct `TaskEvent`

### `toDictionary()`

Convert to dictionary for Flutter EventChannel

## enum `TaskEventType : String`
