# `TaskMultiSelection.swift`

<small>`MainWindow/Tasks/TaskMultiSelection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Tasks/TaskMultiSelection.swift)</small>

## struct `TaskMultiSelectionModifiers : OptionSet, Sendable`

Modifier state supplied by a task row or keyboard event.

The selection model deliberately receives modifiers as data. This keeps
AppKit/SwiftUI event handling out of the selection rules and makes the same
semantics available to mouse, trackpad, and keyboard integrations.

## enum `TaskMultiSelectionKeyCommand : Equatable, Sendable`

## struct `TaskMultiSelectionState : Equatable, Sendable`

Deterministic, ID-based selection state for the Tasks surface.

The model intentionally stores IDs rather than `TaskActionItem` values. A
refresh, reorder, filter, or category change can replace task values without
invalidating a selection. Callers provide an optional complete task-ID set
when rows are deleted or ownership changes so stale IDs can be pruned while
filtered-out but still-existing selections remain selected.

### `selectedIDs(in order: [String]? = nil)`

Returns selected IDs in the supplied visual order, followed by selected
IDs that are hidden from that order in their original selection order.
This is the canonical input order for bulk operations.
