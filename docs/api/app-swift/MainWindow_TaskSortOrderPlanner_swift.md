# `TaskSortOrderPlanner.swift`

<small>`MainWindow/TaskSortOrderPlanner.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/TaskSortOrderPlanner.swift)</small>

## enum `TaskSortOrderPlanner`

Calculates the smallest sort-order write set for a desired category order.

Sort orders are sparse integers inside a category band. Unchanged rows act as
anchors; moved rows are allocated into the gaps between those anchors. A
caller can fall back to the existing category reindexing scheme when the
persisted ranks are not usable or the requested gap is exhausted. Local-only
action-item rows participate in the same SQLite ordering; staged rows do not
have an action_items sort-order column and remain outside this planner.

## enum `Result : Equatable`
