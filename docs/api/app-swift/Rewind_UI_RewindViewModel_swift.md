# `RewindViewModel.swift`

<small>`Rewind/UI/RewindViewModel.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/RewindViewModel.swift)</small>

## enum `RewindCitationFocusResolution : Equatable`

## enum `RewindCitationFocusAdmission : Equatable`

## class `RewindViewModel : ObservableObject`

### `invalidateCitationFocus()`

Cancel any in-flight citation admission immediately when the owner changes. The exact owner
lease is still checked at every async boundary, but this also stops a pending timeline read
from re-admitting a row after the page has reset for the next owner.

### `loadInitialData()`

### `capturedDay(before day: Date)`

The next captured day strictly older than `day` — what "step back" means when most calendar
days hold nothing.

### `dismissRecoveryBanner()`

Dismiss the recovery banner

### `refresh()`

### `filterByApp(_ app: String?)`

### `chooseDate(_ date: Date)`

Move the date control without replacing the all-time timeline source.

### `alignSelectedDay(to date: Date)`

Point the day control at `date` without reloading the timeline.

Opening an all-time search result plays frames from whatever day the result came from, and
the day control has to agree with the picture — otherwise the page says "today" over a frame
from three weeks ago. Reloading here would be wrong: the search results *are* the timeline
while a search is active, so re-reading the day would throw them away.

### `rememberTimelineWindow(from start: Double, to end: Double)`

Preserve the viewport chosen while search results temporarily own `screenshots`, so clearing
the query restores the opened result's time instead of the pre-search window.

### `loadTimelineWindow(from start: Double, to end: Double, showLoading: Bool = false)`

Load a bounded sample for the current continuous viewport. Queries are overscanned by one
quarter-window on either side so a continuing pan keeps drawing while the next read is pending.

### `selectScreenshot(_ screenshot: Screenshot)`

### `selectNextScreenshot()`

### `selectPreviousScreenshot()`

### `contextSnippet(for screenshot: Screenshot)`

Get a context snippet for the current search query on a screenshot

### `matchingBlocks(for screenshot: Screenshot)`

Get matching text blocks for highlighting

### `deleteScreenshot(_ screenshot: Screenshot)`

### `refreshStats()`
