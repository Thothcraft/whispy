# `analytics_manager.dart`

<small>`utils/analytics/analytics_manager.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/analytics_manager.dart)</small>

## enum `ProductErrorKind`

## class `AnalyticsManager`

### `setForeground(bool foreground)`

### `bindIdentity(String? identity)`

Fence synchronously, before any SDK identify/reset operation is scheduled.

### `_notifyIdentity(String? distinctId, bool enabled)`

### `_settleIdentity()`

### `Timer(_retryDelays[_settleAttempts++], ()`

### `recordTelemetryHealth()`

Periodic operational signal; does not recursively emit on queue failures.

### `_reportHealth()`

### `configure(AnalyticsAdapter adapter)`

Inject the analytics adapter at boot. Must be called before [init].
Calling without ever configuring leaves every method as a no-op, which
is the right behavior for environments without an analytics key (e.g.
local dev with no PostHog token).

### `_registerBuildProvenance(AnalyticsAdapter adapter)`

### `resetForTesting()`

### `AnalyticsManager()`

### `setUserAttribute(String key, dynamic value)`

### `setUserAttributes()`

### `setPeopleValues()`

### `_loadPersonPropertyCache()`

### `_persistPersonPropertyCacheEntry(String cacheKey, String value)`

### `_serializePersonPropertyValue(Object value)`

### `_clearPersonPropertyCache()`

### `_persistTrackingPreference(bool enabled)`

### `optInTracking()`

### `optOutTracking()`

### `migrateUser(String newUid)`

### `setNameAndEmail()`

### `_readFlag((a)`

### `isBooleanFeatureEnabledCached(String key)`

### `recordFeatureFlagExposure(String key, String variant)`

PostHog Experiments exposure (`$feature_flag_called`), once per identity/flag/arm; also sets `$feature/<key>`.

### `_enqueueEvent(_QueuedAnalyticsEvent event)`

### `_scheduleFlush()`

### `_requeueOrDrop(_QueuedAnalyticsEvent event)`

### `_retryDelayForAttempt(int attempts)`

### `_scheduleRetry(Duration delay)`

### `_evictStaleTimedEvents()`

### `signInStarted(String provider)`

### `pageOpened(String name)`

### `appEnabled(String appId)`

### `appDisabled(String appId)`

### `appRated(String appId, double rating)`

### `appResultExpanded(ServerConversation conversation, String appId)`

### `languageChanged(String language)`

### `recordingLanguageChanged(String language)`

### `calendarEnabled()`

### `calendarDisabled()`

### `bottomNavigationTabClicked(String tab)`

### `deviceConnected(BtDevice device)`

### `devicePaired(String firstPairedAt)`

### `disconnectReasonFromNative(String? reason)`

### `disconnectAppStateFromNative(String? appState)`

### `_deviceIdentityProperties(BtDevice device)`

### `memorySearched(String query, int resultsCount)`

### `memorySearchCleared(int totalFactsCount)`

### `memoryListItemClicked(Memory memory)`

### `memoryVisibilityChanged(Memory memory, MemoryVisibility newVisibility)`

### `memoriesAllVisibilityChanged(MemoryVisibility newVisibility, int count)`

### `memoriesAllDeleted(int countBeforeDeletion)`

### `_getTranscriptProperties(String transcript)`

### `getConversationEventProperties(ServerConversation convo)`

### `voiceResponseModeChanged(int mode)`

### `setUserProperties(String whatDoYouDo, String whereDoYouPlanToUseYourFriend, String ageRange)`

### `developerModeEnabled()`

### `developerModeDisabled()`

### `deleteUser() => PlatformService.executeIfSupported(PlatformService.isAnalyticsSupported, ()`

### `appsCategoryFilter(String category, bool isSelected)`

### `appsTypeFilter(String type, bool isSelected)`

### `appsSortFilter(String sortBy, bool isSelected)`

### `appsRatingFilter(String rating, bool isSelected)`

### `appsCapabilityFilter(String capability, bool isSelected)`

### `brainMapNodeClicked(String nodeId, String label, String type)`

### `actionItemsViewToggled(bool isGroupedView)`

### `actionItemsDateFilterApplied(String filterType)`

### `actionItemTabChanged(String tabName)`

### `trainingDataOptInSubmitted()`

### `trainingDataOptInApproved()`

### `deletedConversationsFilterToggled(bool showDeleted)`

### `calendarFilterApplied(DateTime startDate, DateTime endDate)`

### `searchQueryEntered(String query, int resultsCount)`

### `conversationSwipedToDelete(ServerConversation conversation)`

### `conversationDetailTabChanged(String tabName)`

### `wrappedGenerationStarted()`

### `_coerceProperty(dynamic value)`

## class `_QueuedAnalyticsEvent`

## Functions

### `_planWire(String? raw)`

### `_intervalWire(String? raw)`

### `_cancelReasonWire(String? raw)`
