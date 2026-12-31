# `SuggestedTasksSection.swift`

<small>`MainWindow/Tasks/SuggestedTasksSection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Tasks/SuggestedTasksSection.swift)</small>

## enum `SuggestedTasksPresentationPolicy`

Keeps the suggested-task fetch visible without adding or removing a row
above the task list while the result is pending.

## enum `SuggestedRowDismissal`

Exit timing matches `TaskRow.handleToggle`: confirm the control, then fade
the row, then mutate so the row never pops away under the click.

## enum `Kind : Equatable`

## struct `SuggestedCandidateDismissChoice : Identifiable, Equatable`

One optional dismiss-attribution choice. An explicit `Identifiable` type
keeps ForEach and release type-checking off tuple key-paths.

## enum `SuggestedCandidateDismissReasons`

Optional dismiss attribution choices shared by Suggested reject and tests.

## struct `SuggestedTasksLoadingIndicator : View`

## struct `SuggestedTasksSection : View`

## struct `AutoAcceptedTaskWhyButton : View`

## Functions

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: NSView, context: Context)`

### `sizeThatFits(_ proposal: ProposedViewSize, nsView: NSView, context: Context)`
