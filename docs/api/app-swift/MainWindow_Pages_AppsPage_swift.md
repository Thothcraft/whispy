# `AppsPage.swift`

<small>`MainWindow/Pages/AppsPage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/AppsPage.swift)</small>

## enum `AppsPageCategoryFilter`

## enum `Selection : Equatable`

## enum `AppsFilteredResultsPresentation : Equatable`

## enum `AppsAllSearchPresentation : Equatable`

## struct `AppsPage : View`

## struct `ImportConnector : Identifiable`

## class `ImportConnectorStatusStore : ObservableObject`

### `setSessionUserID(_ userID: String?)`

### `snapshot(for connector: ImportConnector)`

### `markDisconnected(connectorID: String)`

### `refresh()`

### `refreshPersistedManualImportMetrics()`

### `hasEverSynced(connectorID: String)`

Whether this connector has ever completed an import for the current owner.

Deliberately different from `snapshot(for:).isConnected`, which reports
*currently usable* access: Apple Notes reads as not-connected until a live
re-import re-proves its revocable folder grant. That is right for a status
row and wrong for deciding whether to pitch the integration — a user who
imported Notes in March has already heard the pitch and taken it.
Reads the persisted keys rather than the in-memory snapshot, because the
caller is long-lived: a retained store would keep answering from the
metrics it loaded at init and would go on offering an integration the user
connected from the Apps tab a minute ago.

## struct `ConnectorMetrics`

## struct `Snapshot`

## struct `ImportsSection : View`

## struct `ImportConnectorRow : View`

## struct `ImportConnectorCard : View`

## struct `ImportConnectorActionButton : View`

Labels drawn inside a caller's plain `Button` (the whole card is the click target), so they cannot
take a `ButtonStyle`. They draw `OmiButtonStyle`'s compact capsule from its own decisions instead,
so a connector's Connect reads as the same control as every other compact button.

## struct `ConnectionModalActionButton : View`

## struct `ImportConnectorSheet : View`

## struct `ShimmerView : View`

## struct `ShimmerAppCard : View`

## struct `HorizontalAppSection : View`

## struct `AppGridSection : View`

## struct `CompactAppCard : View`

## struct `AppCard : View`

## struct `AppActionButton : View`

The one Open/Install button, at one size, on every app card. The label keeps its width while the
spinner shows so the card does not reflow under the pointer.

## struct `AppFilterSheet : View`

## struct `FilterChip : View`

## struct `AppDetailSheet : View`

## enum `PrimaryAppAction : Equatable`

The primary action the detail-sheet button offers, derived once from the
app's enabled + external-integration state. Single source of truth so the
button's label and its action can never diverge: previously an enabled
non-external app rendered an "Open" label whose action fell through to a
destructive `toggleApp` (disable), silently uninstalling the app on tap.

## struct `AddReviewSheet : View`

## struct `StarRatingPicker : View`

## struct `CapabilityBadge : View`

## struct `ReviewCard : View`

## struct `FlowLayout : Layout`

### `makeCache(subviews: Subviews)`

### `sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout CacheData)`

### `placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout CacheData)`

## struct `CacheData`

## struct `FlowResult`

## struct `CreateAppCard : View`

Simple card button for creating apps or persona
