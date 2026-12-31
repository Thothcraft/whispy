# `app_provider.dart`

<small>`providers/app_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/app_provider.dart)</small>

## class `AppProvider extends BaseProvider`

### `getAppFromId(String id)`

### `getAppDetails(String id)`

### `updateInstalledAppsOptionSelected(bool value)`

### `addOrRemoveFilter(String filter, String filterGroup)`

### `addOrRemoveCategoryFilter(Category category)`

### `addOrRemoveCapabilityFilter(AppCapability capability)`

### `isFilterSelected(String filter, String filterGroup)`

### `isCategoryFilterSelected(Category category)`

### `isCapabilityFilterSelected(AppCapability capability)`

### `clearFilters()`

### `clearUserData()`

### `removeFilter(String filterGroup)`

### `isFilterActive()`

### `isSearchActive()`

### `searchApps(String query)`

### `_hasServerSideFilters()`

### `performServerSearch()`

### `_runOneSearch(int revisionBeingSearched)`

Runs one search request and publishes it only if it is still the current one.

### `_selectedCategoryId()`

### `_selectedMinRating()`

### `_selectedCapabilityId()`

### `applyFilters()`

### `filterApps()`

### `setIsLoading(bool value)`

### `_beginCatalogLoad()`

### `_endCatalogLoad()`

### `setSelectedChatAppId(String? appId)`

### `getSelectedApp()`

### `setAppLoading(int index, bool value)`

### `clearSearchQuery()`

### `ensureCatalogLoaded()`

Loads what the app catalog (Settings → Integrations) draws. Keyed on [groupedApps], not [apps]:
start-up fills [apps] from the cache, but only a catalog fetch fills the groups.

### `getApps()`

### `unawaited(()`

### `_loadApps()`

### `getPopularApps()`

### `_loadPopularApps()`

### `updateLocalApp(App app)`

### `updateLocalAppReviewResponse(String appId, String response, String reviewId)`

### `checkIsAppOwner(String? appUid)`

### `setIsAppPublicToggled(bool value)`

### `deleteApp(String appId)`

### `toggleAppPublic(String appId, bool value)`

### `_scheduleAppsRefresh()`

### `refreshAppsAfterChange()`

### `forceRefreshApps()`

### `setAppsFromCache()`

### `updatePrefApps()`

### `setApps()`

### `_doesAppMatchFilters(App app)`

### `_getSortComparator()`

### `_updateFilteredAppStatus(App toggledApp)`

### `toggleApp(String appId, bool isEnabled, int? idx)`

### `dispose()`
