# `siri_integration.dart`

<small>`services/siri_integration.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/siri_integration.dart)</small>

## class `_PendingSiriReconcile`

## class `SiriIntegration extends SiriEventsApi`

The native index receives projections only after Dart's authoritative state
has accepted a fetch or mutation. All methods are inert on Android.

### `installEvents()`

### `_drainLaunchTelemetry()`

The launch drain destructively takes the native telemetry buffer, so it
must not race startup auth: events emitted before identity binding land in
the pre-auth analytics epoch and are discarded when bindIdentity clears
the queue. Wait for that bind (signed in or explicitly signed out) first.

### `drain()`

### `_flushTelemetry().catchError((Object error)`

### `_enqueueIndex(Future<void> Function(SiriIntegration) work)`

Submit projections in UI order without making the UI wait for Spotlight.
The owner is captured at submission, so an old account's queued rows can
never be projected into a newly bound account.

### `queueIndex(Future<void> Function(SiriIntegration) work)`

### `_clearPendingRemovals()`

### `_fenceIneligible(String type, Iterable<String> ids, int epoch)`

### `_checkFenceBudget()`

### `_allowsRow(String type, String id, int sourceEpoch)`

### `_retryLater(String uid, int generation)`

### `_scheduleRemovalRetry(String uid, int generation)`

### `_flushPendingWork(String uid, int generation)`

### `_flushPendingRemovals(String uid, int generation)`

### `_nativeOperation(()`

### `_removeRequired(String uid, int generation, String type, Iterable<String> ids)`

### `queueReconcileMemories(List<Memory> rows)`

### `queueDelete(String type, String id)`

### `refreshAuthoritativeTasks(expectedUid: expectedUid).catchError((Object error)`

### `prepareForSignOut()`

This privacy fence bypasses the index queue: a stuck Spotlight operation
must not delay Firebase sign-out or leave engine-free Siri authorized.

### `accountChanged(User? user)`

### `_scheduleOwnerWideRefresh(String uid, int generation)`

### `Timer(const Duration(seconds: 2), ()`

### `refreshOwnerWideIndex()`

Runs outside UI pagination and only reconciles an authoritative, complete
traversal. A capped, truncated, decoded-partial, or failed page is additive.

### `_refreshOwnerWideTasks(String uid, int generation)`

### `_refreshOwnerWideConversations(String uid, int generation)`

### `refreshSession(User user)`

### `_conversationProjection(List<ServerConversation> rows, int sourceEpoch)`

### `_memoryProjection(List<Memory> rows, String uid, int sourceEpoch)`

### `refreshAuthoritativeMemories()`

The normal Memories view can be useful-now or device filtered. Read the
owner-wide all view separately before removing any absent private item.
A failed, truncated or capped traversal remains additive only.

### `_taskProjection(List<ActionItemWithMetadata> rows, int sourceEpoch)`

### `isEnabled()`

### `appShortcutsAvailable()`

Whether the running Runner can serve App Shortcuts UI. False on Android,
on stable-compiler (Xcode 26.6) builds where the Siri toolchain compiled
out, and whenever the native bridge cannot answer. Callers must treat
false or an error as "do not request omi/shortcuts_button".

### `setEnabled(bool enabled)`

### `deliverPendingRoute()`

### `memoryCreated(String id)`

### `taskChanged(String id)`

### `setListening(bool enabled)`

### `setCurrentScreen(String route, String? id)`

### `donateUiAction(String type, String id)`
