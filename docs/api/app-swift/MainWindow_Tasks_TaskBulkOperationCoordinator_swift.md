# `TaskBulkOperationCoordinator.swift`

<small>`MainWindow/Tasks/TaskBulkOperationCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Tasks/TaskBulkOperationCoordinator.swift)</small>

## enum `TaskBulkAction : Equatable, Sendable`

## struct `TaskBulkTarget`

## enum `TaskBulkTaskStatus : Equatable, Sendable`

## struct `TaskBulkTaskResult : Equatable, Sendable`

## struct `TaskBulkOperationReport : Equatable, Sendable`

## struct `TaskBulkOperationHooks`

Operation closures are the integration boundary for TasksPage. The
coordinator owns selection snapshotting, applicability, ordering, one-time
delete confirmation, re-entrancy, and per-row error reporting; the page
supplies the existing TasksViewModel/TasksStore mutations.

## class `TaskBulkOperationCoordinator`
