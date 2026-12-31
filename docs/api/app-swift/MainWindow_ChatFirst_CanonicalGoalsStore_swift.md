# `CanonicalGoalsStore.swift`

<small>`MainWindow/ChatFirst/CanonicalGoalsStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/CanonicalGoalsStore.swift)</small>

## protocol `CanonicalGoalsClient : AnyObject, Sendable`

The narrow canonical-goal contract shared by the universal Chat renderers
and Goals destination. It intentionally has no relationship to the
Dashboard recommendation/outbox state.

## extension `APIClient : CanonicalGoalsClient`

## class `CanonicalGoalsStore : ObservableObject`

### `activate(capability: ChatFirstCapabilityProjection)`

Called exclusively by `ChatFirstShell` with its one app-session sample.
A changed/missing owner fails closed to an unavailable projection rather
than letting a new account consume a previous account's goal state.

### `resetSessionState()`

### `load()`

### `loadDetail(goalID: String)`

### `setAsFocus(goalID: String)`

## enum `Availability : Equatable`

## enum `ChatFirstGoalDetailPolicy`

Pure detail presentation rules keep generated aggregate task records as
display references. They are never converted into mutable task models.
