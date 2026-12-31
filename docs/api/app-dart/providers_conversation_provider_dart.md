# `conversation_provider.dart`

<small>`providers/conversation_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/conversation_provider.dart)</small>

## class `ConversationProvider extends ChangeNotifier`

### `setHomeCardSelectionSeeds(List<ServerConversation> seeds)`

### `refreshTypedDetail(String id)`

### `_projectTypedList(ApiResult<List<ServerConversation>> result)`

### `_loadSettings()`

### `_setupMergeListener()`

### `unawaited(onMergeCompleted(event.mergedConversationId, event.removedConversationIds).catchError((Object _)`

### `resetGroupedConvos()`

### `clearUserData()`

### `updateSearchedConvoDetails(String id)`

### `setSpeakerFilter(String? speakerId)`

### `searchMoreConversations()`

### `groupedSearchConvoIndex(ServerConversation convo)`

### `applyConversationReprocessResult(ServerConversation updated)`

Apply a list-row reprocess response: processing/merging rows leave the
completed list and join the processing skeleton; a titled (or otherwise
settled) result upserts in place.

### `removeProcessingConversation(String conversationId)`

### `_bumpProcessingStateRevision(String conversationId)`

### `onConversationTap(String conversationId)`

### `toggleDiscardConversations()`

### `toggleShortConversations()`

### `setShortConversationThreshold(int seconds)`

### `toggleStarredFilter()`

### `toggleDailySummaries()`

No-op: see [showDailySummaries].

### `checkHasDailySummaries()`

Check if user has any daily summaries

### `filterByFolder(String? folderId)`

Filter conversations by folder

### `setLoadingConversations(bool value)`

### `_setLoadingConversationSearch(bool value)`

### `refreshConversations()`

### `forceRefreshConversations()`

### `SharedPreferencesUtil().uid != owner)`

### `_scheduleInitialFetchRetry()`

### `_cancelInitialFetchRetry()`

### `_filterOutConvos(List<ServerConversation> convos)`

### `setSearchDateRange(DateTime? start, DateTime? end)`

Set search date range (start and end). Null = no limit on that side.

Dates are normalized to day boundaries so the selected final calendar day
is included: [start] is set to the start of its day (00:00:00) and [end]
is set to the end of its day (23:59:59.999), matching how the server
interprets the ISO-8601 bounds.

### `clearSearchDateRange()`

Clear the search date range filter

### `filterConversationsByDateRange(DateTime? start, DateTime? end)`

The one conversation date filter (docs/ux-contract.md; hub audit #23): it narrows the list and,
while a search is active, the search too, so the calendar button never switches what it filters.
Applying or clearing it keeps the current search. Inclusive of both the start and end day.

### `_groupSearchConvosByDateWithoutNotify()`

### `_groupConversationsByDateWithoutNotify()`

### `_visibleRows(List<ServerConversation> source)`

The rows the list shows: client-side filters, then one row per recorded
event ([CaptureGroupPresentation.collapse]). A row hidden behind its
event's row leaves the merge selection, so a merge never acts on a
conversation the user can no longer see.

### `loadedConversationById(String id)`

A loaded conversation by id, including a recording hidden behind its
event's row (the list keeps every server row; only the display collapses).

### `_buildGroupedByDate(Iterable<ServerConversation> source)`

Buckets conversations into day-keyed groups, sorted newest-first both
at the day-group level and within each day.

Why the explicit re-ordering at the end matters: the backend returns
conversations ordered by `created_at` DESC, but we bucket by
`started_at` (falling back to `created_at`). For re-processed or
merged conversations these two timestamps diverge — a conversation
merged today with the original recording date of, say, May 9 lands
at the top of the API response (newest `created_at`) and creates
the `May 9` day-bucket first. Dart's default Map iterates in
insertion order, so without this sort step the UI would render
`May 9` above today/yesterday. Rebuilding the map in descending
key order fixes the day-group display order.

### `groupConversationsByDate()`

### `groupSearchConvosByDate()`

### `updateActionItemState(String convoId, bool state, int i, DateTime date)`

### `getMoreConversationsFromServer()`

### `applySpeakerPromptIdentities(GeneratedSpeakerTagPromptAnswerResponse result)`

Apply only the server-returned segment IDs; repeated speaker numbers carry no authority.

### `showEmptyRecordingExplanation()`

### `claimDiscardedOnlyExplanation()`

Sets the discarded-only empty state whenever that is still true.
[DiscardedOnlyClaim.alreadyShown] still lets the caller emit once per capture.

### `clearEmptyRecordingExplanation()`

### `_setHomeEmptyExplanation(HomeEmptyExplanation next)`

### `updateConversationInSortedList(ServerConversation conversation)`

### `_restoreSiriAfterOptimisticDelete(ServerConversation conversation)`

### `_filterPendingDeletes(List<ServerConversation> items)`

### `commitPendingDelete(String conversationId)`

Sends a pending delete now (its Undo toast closed without Undo). No-op once sent or restored.

### `_cancelPendingDeleteTimers()`

### `deleteConversationOnServer(String conversationId)`

### `_queueConversationPersistence(()`

### `_inServerDeleteTurn(Future<bool> Function() send)`

### `_removeConfirmedDeleteFromLists(String id)`

### `withoutDeleted(List<ServerConversation> rows)`

### `undoDeletedConversation(ServerConversation conversation)`

Restores a conversation whose delete is still pending. Does nothing once the DELETE was sent.

### `dispose()`

### `setIsFetchingConversations(bool value)`

### `updateActionItemDescriptionInConversation(String conversationId, int itemIndex, String newDescription)`

### `deleteActionItemAndUpdateLocally(String conversationId, int itemIndex, ActionItem actionItem)`

### `ensureConversationInGroup(ServerConversation conversation)`

Places [conversation] in its local-day group if it isn't there yet and
returns that group's key, so a caller navigating straight to a detail page
selects the same day the list groups it under.

### `getConversationIndexById(String id, DateTime date)`

### `updateSyncedConversation(ServerConversation conversation)`

### `isConversationMerging(String conversationId)`

Check if a conversation is currently being merged
Checks both local state and the conversation's actual status from server

### `enterSelectionMode()`

Enter selection mode for merge

### `exitSelectionMode()`

Exit selection mode and clear selections

### `markSelectedAsMergingAndExit()`

### `toggleConversationSelection(String conversationId)`

Toggle selection of a conversation

### `isConversationSelected(String conversationId)`

Check if a conversation is selected

### `isConversationEligibleForMerge(String conversationId)`

Check if a conversation is eligible for merge selection

A conversation is eligible if:
- It's not locked
- It's not currently being merged

No time gap restrictions - user can merge any conversations they want.

### `_persistMergeWatches()`

### `_restoreMergeWatches()`

## Functions

### `conversationLocalDayKey(DateTime timestamp)`

Day-bucket key for a conversation timestamp, in the viewer's **local** timezone.

`started_at`/`created_at` arrive as UTC (ISO-8601 `Z`), so bucketing by their raw
UTC `year/month/day` filed an early-morning-local conversation under the previous
day for any UTC+ viewer — it vanished from the "Today" group even though the
local-day date filter still found it (#10198). Truncating the *local* calendar day
keeps grouping consistent with the local-day filter and the Today/Yesterday labels.

### `groupSearchResultsPreservingRank(Iterable<ServerConversation> source)`

Search results keep server rank: day buckets appear in first-hit order,
and items inside a day stay in ranked order (no recency re-sort).
