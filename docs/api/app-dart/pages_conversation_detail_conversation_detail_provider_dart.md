# `conversation_detail_provider.dart`

<small>`pages/conversation_detail/conversation_detail_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/conversation_detail_provider.dart)</small>

## enum `ConversationDetailLoad`

Where the open conversation's full detail fetch stands. The page renders the list's copy first;
a tab with nothing to show yet uses this to say "loading" or "couldn't load" instead of blank.

### `_bridgedId(String conversationId)`

### `beginSpeakerLabelingSession()`

Starts a labeling pass on the open conversation; a no-op while one is already running.

### `_endLabelingSession()`

### `leaveSpeakerLabelingSession(String conversationId)`

The detail page went away mid-pass: auto-confirm through the page-exit path, whose result never
touches whatever the provider shows next.

### `undoLastSpeakerLabel()`

Puts back the labels the last action in this pass replaced, and saves them again. Best effort:
lines whose restore failed roll forward to what the server still has.

### `_dropSpeakerRefreshState(String conversationId)`

### `_pruneSpeakerSessionState(String conversationId)`

### `_finishSpeakerSave(ServerConversation target)`

### `_scheduleAutomaticSpeakerSummaryRefresh(String conversationId)`

### `_finishSpeakerLabelingSession()`

### `_flushEndedSpeakerLabelingSession(String conversationId)`

### `_regenerateSpeakerSummaryAfterExit(String conversationId)`

### `_speakerConversationDeleted(current.id))`

### `rejectSpeakerLabel(TranscriptSegment segment, SpeakerRejection kind)`

Tells Omi the label on [segment]'s voice is wrong: every line of that voice carrying the same
label is cleared at once, and restored if the server did not accept the rejection.

### `identical(conversationOrNull, target))`

### `hasHydratedDetail(String id)`

### `toggleEditSegmentLoading(bool value)`

### `setShowUnassignedFloatingButton(bool value)`

### `saveEditingSegmentText(int segmentIndex, String newText)`

### `_saveEditingSummary(String? appId, String newContent)`

### `persistSummaryEdit(String conversationId, String? appId, String content)`

### `saveEditingSummarySelection(ConversationSummarySelection selection, String newContent)`

Save an edit against the same summary identity used for display. Legacy
app output without an id, duplicate app ids, and stale selections are
read-only because the current mutation API addresses results by app id.

### `toggleIsTranscriptExpanded()`

### `setProviders(AppProvider provider, ConversationProvider conversationProvider)`

### `updateLoadingState(bool loading)`

### `setSelectedAppForReprocessing(App app)`

### `clearSelectedAppForReprocessing()`

### `updateConversation(String conversationId, DateTime date)`

### `updateEventState(bool state, int i)`

### `updateActionItemState(bool state, int i)`

### `saveTitle(String text)`

Saves an edited title. Resolves null when nothing changed (blank or identical text keeps the
current title), true when the server accepted it, false when it did not (the old title is
restored).

### `deleteActionItem(int i)`

### `undoDeleteActionItem(int idx)`

### `deleteActionItemPermanently(ActionItem item, int itemIdx)`

### `updateAppResponseExpanded(int index)`

### `initConversation()`

### `reportReprocessCrash(Object error, StackTrace stackTrace, ServerConversation target)`

### `_finishReprocessLoading()`

### `_failReprocess(ServerConversation target, String? appId, SummaryFailureKind kind)`

### `getSummarySelection()`

Returns the explicit source and body used by every summary surface.

### `getSuggestedApps()`

Returns the list of suggested summarization apps for this conversation

### `getAvailableSuggestedApps()`

Returns the list of suggested apps that are available in the current apps list

### `isAppSuggested(String appId)`

Checks if an app is in the suggested apps list

### `setCachedConversation(ServerConversation conversation)`

### `_adoptBridgedConversation(String donorId, ServerConversation survivor)`

The open sync donor was bridged into [survivor]: it becomes the open conversation, and every
piece of speaker state follows it, so a labeling pass in progress stays open (bar, Undo, Done)
and its single regeneration targets the survivor.

### `_followServerTitle(ServerConversation next)`

### `updateFolderIdLocally(String? newFolderId)`

### `updateVisibilityLocally(ConversationVisibility newVisibility)`

### `unlinkCalendarEvent()`

Unlinks the calendar event from the current conversation

### `_updateLocalConversationWithCalendarEvent(CalendarEventLink? calendarEvent)`

Helper method to update the local conversation state with a calendar event

### `autoLinkCalendarEvent()`

Auto-links the conversation to the best overlapping calendar event

### `linkCalendarEvent(String eventId)`

Links the conversation to a specific calendar event by event ID

### `listCalendarEventsForPicker()`

Lists Google Calendar events around the conversation time for the picker UI

### `dispose()`

## class `_SpeakerLabelUndo`

One labeling action in a pass: the labels its lines had before, for Undo.
