# `TasksStore.swift`

<small>`Stores/TasksStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Stores/TasksStore.swift)</small>

## struct `ActionItemMetadataBox : @unchecked Sendable`

Sendable carrier for `[String: Any]` task metadata that must cross an actor
boundary into `APIClient` / `ActionItemStorage`. The wrapped dictionary is
built on the main actor and only read (never mutated) by the receiving
actor, so the unchecked Sendable conformance is sound.

## class `TasksStore : ObservableObject`

### `resetSessionState()`

### `loadTasksIfNeeded(expectedOwnerID: String? = nil)`

Load incomplete tasks if not already loaded (call this on app launch)

### `loadTasks(expectedOwnerID: String? = nil)`

Legacy method - loads incomplete tasks

### `isCurrent(_ lease: OwnerOperationLease)`

### `syncScoresToBackend(lease: OwnerOperationLease)`

## struct `DashboardTaskSnapshot`

## struct `ToggleOperationOverrides`

## enum `TaskUpdateRemoteFailureBehavior : Equatable, Sendable`

Legacy surfaces deliberately preserve a local edit while offline; the
universal inline task controls roll a rejected mutation back instead.

## enum `TaskUpdateOutcome : Equatable, Sendable`

## enum `BulkDeleteOutcome : Equatable, Sendable`

## struct `TaskUpdateOperationOverrides`

## struct `OwnerBoundOperations`

Controllable seams for owner-bound reads and writes. Production callers
use the defaults; tests suspend individual operations to prove that an
owner change fences every later cache/UI/defaults publication.

## struct `ActionItemsPage`

## struct `IncompleteTaskSurface`

## struct `OwnerOperationLease : Equatable, Sendable`
