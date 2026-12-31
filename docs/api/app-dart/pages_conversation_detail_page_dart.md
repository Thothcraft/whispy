# `page.dart`

<small>`pages/conversation_detail/page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/page.dart)</small>

## class `ConversationDetailPage extends StatefulWidget`

## class `_DetailBarBackdrop extends StatelessWidget`

Solid page colour from the screen edge up through the floating bar, fading out above it. Paint
only; a [Stack] child placed before the bar.

### `build(BuildContext context)`

## Functions

### `_onRouteIdentityChanged()`

### `_updateSearchResults()`

### `countIn(String text)`

### `_navigateSearch(bool next)`

### `setState(()`

### `getCurrentResultIndexForHighlighting()`

### `_closeSearch()`

### `_closeSearchIfEmpty()`

### `_indexForTab(ConversationTab tab) => switch (tab)`

### `_openSummaryTab()`

Brings the Summary tab forward. A reprocess started elsewhere (the ⋯ menu on Transcript,
a failed-transcript retry) shows its progress and, with the v2 gate, its failure card there.

### `_summaryTabIsVisible()`

### `_syncLiveSummaryTimer()`

### `_claimSummaryOpen(int open)`

### `_onDetailTabTap(int index)`

### `_onDetailTabScroll(ScrollNotification notification)`

### `_scheduleSummaryOpen()`

### `_onTabChanged()`

### `initState()`

### `_recordResultViewed(ConversationDetailProvider provider, int identityEpoch)`

### `_hasRenderedDetailContent(ConversationDetailProvider provider)`

### `_selectInitialTabIfNeeded(ServerConversation conversation)`

### `_showActionItemInTranscript(List<String> sourceSegmentIds)`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `dispose()`

### `_delay(Duration duration)`

### `_cancelOwnedTimers()`

### `_showShareToContactsBottomSheet()`

Show the share to contacts bottom sheet

### `_getTabTitle(BuildContext context, ConversationTab tab)`

### `_maybePlayInitialSeek()`

### `_openRecordings(List<CaptureRecording> recordings)`

### `_openRecording(CaptureRecording recording)`

Opens another device's recording of this event: the loaded row when the
list has it (even hidden behind the event's row), otherwise a fetch.

### `_separateRecording(CaptureRecording recording)`

Separation is sticky on the server; afterwards the detail and the list
reload so both show the new membership.

### `_handleMenuSelection(BuildContext context, String value, ConversationDetailProvider provider)`

### `_handleLinkEvent(BuildContext context, ConversationDetailProvider provider)`

### `_handleDelete(BuildContext context, ConversationDetailProvider provider)`

One delete path with the list (D5): confirm unless opted out, close the page, then the list
shows Undo while the provider holds the server delete back.

### `_copyContent(BuildContext context, String content, String? what)`

### `_downloadAudio(BuildContext context, ConversationDetailProvider provider)`

### `showFailure()`

### `_toggleStarred(ConversationDetailProvider provider)`

### `_shareConversation(ConversationDetailProvider provider)`

Shares the conversation's link. A private conversation is made public only after the reader
agrees ("Anyone with the link can view"), and goes back to private if the share sheet reports
that it was dismissed without sharing.

### `_makePrivate(ConversationDetailProvider provider)`

### `_exportTranscript(ConversationDetailProvider provider)`

Writes the full transcript to a text file, then opens the share sheet with it. The file is
written first so a failure lands here, not as an unhandled error behind the sheet.

### `_menuItems(BuildContext context, ConversationDetailProvider provider)`

### `_openAskOmi(ConversationDetailProvider provider)`

Ask about this conversation (#4515), from the bottom bar's Ask button or Ask Omi bar. Chat is a
pushed page (D1).

### `isVerified()`

### `_buildHeaderActions(BuildContext context, ConversationDetailProvider provider)`

Header actions: Star and Share as 44pt icon buttons, then one overflow holding the summary
template, Rename, Move to Folder, Recordings and the rest, Delete last. Ask Omi is the bottom bar.
While the conversation is still going, Share is hidden until it ends.

### `_onSearchChanged(String value)`

### `build(BuildContext context)`
