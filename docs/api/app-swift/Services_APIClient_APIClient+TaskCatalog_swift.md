# `APIClient+TaskCatalog.swift`

<small>`Services/APIClient/APIClient+TaskCatalog.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+TaskCatalog.swift)</small>

## struct `ActionItemsListResponse : Decodable`

Response wrapper for paginated action items list
Accepts both "action_items" (/v1/action-items) and "items" (/v1/staged-tasks) keys.

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

### `getActionItem(id: String)`

Fetches one action item by backend ID.

### `shareTasks(taskIds: [String])`

Shares tasks and returns a shareable URL

## struct `ShareRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

### `getCandidateWorkflowControl()`

### `getCanonicalCandidate(candidateID: String)`

## extension `APIClient`

### `listCanonicalCandidates(status: String, limit: Int)`

### `updateSuggestedTaskDescription(id: String, description: String)`

## extension `APIClient`

### `getWhatMattersNow(deviceID: String? = nil)`

### `getCanonicalGoals(includeEnded: Bool = true)`

### `getCanonicalGoalDetail(goalID: String)`

## struct `Request : Encodable`

## struct `Request : Encodable`

## struct `Request : Encodable`

## struct `ShareTasksResponse : Codable`

Response types for task sharing

## extension `APIClient`

### `getStagedTasks(limit: Int = 100, offset: Int = 0)`

Fetches staged tasks ordered by relevance score

### `deleteStagedTask(id: String)`

Hard-deletes a staged task

### `batchUpdateStagedScores(_ scores: [(id: String, score: Int)])`

Batch update relevance scores for staged tasks

## struct `CreateRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `ScoreUpdate : Encodable`

## struct `BatchRequest : Encodable`

## struct `StatusResponse : Decodable`

## struct `PromoteResponse : Codable`

Response for staged task promotion

## enum `CodingKeys : String, CodingKey`
