# `AppProvider.swift`

<small>`Providers/AppProvider.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/AppProvider.swift)</small>

## enum `AppFilterResultsQueryState : Equatable`

The lifecycle of the currently selected marketplace filter query. `filteredApps == nil`
is not enough to distinguish a query that has not produced a result from a completed
query with no matches.

## class `AppProvider : ObservableObject`

### `resetSessionState()`

### `fetchChatAppsForStartup()`

Fetch only chat-capable apps for startup chat picker warmup.
The full Apps page still loads categories, capabilities, ratings, and all groups on first use.

### `fetchApps()`

Fetch all apps data using v2/apps endpoint (grouped by capability, matching Flutter)

### `enrich(_ list: inout [OmiApp])`

### `searchApps()`

Search apps with current filters

### `loadMoreFilteredApps()`

Load more apps for the current search/filter set.

### `clearCategoryFilter()`

Clear category filter results

### `fetchEnabledApps()`

Fetch user's enabled apps

### `fetchUserExtensions()`

Re-scan the user's local skills and MCP servers under ~/.omi.

### `refreshMcpStatuses()`

Ask every configured server whether it actually answers. Probes run concurrently and publish
as they land, so one slow server does not hold the others' status.

### `fetchMcpCatalog(search: String)`

Marketplace catalogs. The service is fail-open, so a failure lands here as an empty list and
the installed sections above it are unaffected.

Results are held for the session and keyed by query: browsing away from the tab and back
otherwise re-ran dozens of requests — the catalogs each resolve one detail fetch per entry —
for a list the user just looked at.

### `fetchSkillCatalog(search: String)`

### `toggleApp(_ app: OmiApp)`

Toggle app enabled state

### `enableApp(_ app: OmiApp)`

Enable an app

### `disableApp(_ app: OmiApp)`

Disable an app

### `isAppLoading(_ appId: String)`

Check if an app is currently loading

### `apps(forCategory category: String)`

Get apps filtered by category (supports special section IDs)

### `clearFilters()`

Clear all marketplace filter/search state. Fresh catalog presentations
(the Home popup) call this so they open on the unfiltered sections
instead of whatever filters an earlier visit left behind. Results from
searches still in flight are discarded by their `currentFilterKey`
guard once this runs.
