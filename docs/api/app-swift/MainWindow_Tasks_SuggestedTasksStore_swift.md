# `SuggestedTasksStore.swift`

<small>`MainWindow/Tasks/SuggestedTasksStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Tasks/SuggestedTasksStore.swift)</small>

## protocol `SuggestedTasksClient : AnyObject, Sendable`

### `getCandidateWorkflowControl()`

### `listCanonicalCandidates(status: String, limit: Int)`

### `updateSuggestedTaskDescription(id: String, description: String)`

## extension `APIClient : SuggestedTasksClient`

## protocol `CanonicalCandidateReceiptInvalidating : Sendable`

Clears the matching local canonical outbox receipt after Suggested dismiss/reject
so paraphrase reuse does not keep a dead Candidate id for the rest of the
30-minute burst window. Owner-aware and throwing: callers durable-queue and
only acknowledge success after this returns `true` (at least one receipt
terminalized). A `false` result is a normal zero-match — retain for retry.

### `invalidateLocalReceipt(candidateID: String, ownerID: String)`

## struct `StagedCanonicalCandidateReceiptInvalidator : CanonicalCandidateReceiptInvalidating`

### `invalidateLocalReceipt(candidateID: String, ownerID: String)`

## protocol `PendingCanonicalReceiptInvalidationPersisting : AnyObject`

### `load(ownerID: String)`

### `save(_ candidateIDs: Set<String>, ownerID: String)`

## class `PendingCanonicalReceiptInvalidationDefaults : PendingCanonicalReceiptInvalidationPersisting`

### `load(ownerID: String)`

### `save(_ candidateIDs: Set<String>, ownerID: String)`

## enum `SuggestedCardAction : String, Equatable, Hashable`

## enum `SuggestedCardState : Equatable`

## enum `SuggestedActionPolicy`

## struct `SuggestedCandidate : Identifiable, Equatable`

## protocol `SuggestedSuppressionPersisting : AnyObject`

### `currentOwnerID()`

### `load(ownerID: String)`

### `save(_ suppressions: [String: Date], ownerID: String)`

## class `SuggestedSuppressionDefaults : SuggestedSuppressionPersisting`

### `currentOwnerID()`

### `load(ownerID: String)`

### `save(_ suppressions: [String: Date], ownerID: String)`

## struct `PendingSuggestedFeedback : Codable`

## protocol `SuggestedFeedbackOutboxPersisting : AnyObject`

### `currentOwnerID()`

### `load(ownerID: String)`

### `save(_ entries: [PendingSuggestedFeedback], ownerID: String)`

## class `SuggestedFeedbackOutboxDefaults : SuggestedFeedbackOutboxPersisting`

### `currentOwnerID()`

### `load(ownerID: String)`

### `save(_ entries: [PendingSuggestedFeedback], ownerID: String)`

## class `SuggestedTasksStore : ObservableObject`

### `load()`

### `revealCandidateForNavigation(_ record: OmiAPI.CandidateRecord)`

### `presented(candidateID: String)`

### `doNow(candidateID: String, editedTitle: String?)`

### `later(candidateID: String)`

### `dismiss(candidateID: String, reason: OmiAPI.TaskIntelligenceFeedbackReason?)`

### `automationDump()`

### `registerAutomationActions()`
