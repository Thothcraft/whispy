# `conversation_list_item.dart`

<small>`pages/conversations/widgets/conversation_list_item.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/conversation_list_item.dart)</small>

## class `ConversationListItem extends StatefulWidget`

## class `_ConversationListItemState extends State<ConversationListItem>`

### `initState()`

### `_onPendingChanged()`

Title and retry area follow the not-transcribed set, including marks made on other surfaces.

### `didUpdateWidget(covariant ConversationListItem oldWidget)`

### `_offerAtCapIfLocked()`

The free allowance locked a conversation the reader can see: the cap offer, once.

### `dispose()`

### `_onReprocess()`

### `_buildSummaryRetry(BuildContext context)`

"Summary failed · Retry": shown only when the server says a reprocess can succeed. A row the
server said is still awaiting transcription gets a plain waiting status and no retry.

### `_open(BuildContext context, ConversationProvider provider)`

### `_rowActionAnalytics(ConversationRowAction action, bool starred) => switch (action)`

### `_showActions(BuildContext context, ConversationProvider provider)`

Long-press: the row's one context menu (hub audit #7). Multi-select is one of its entries.

### `build(BuildContext context)`

### `setState(()`

### `onTap()`

### `_buildCardContent(BuildContext context, Future<void> Function() onTap)`

### `_buildMetaRow(BuildContext context)`

Time and length, with the New badge beside them (hub audit #16) and the star.

### `_buildMobileLayout(BuildContext context)`

### `_searchSnippetText()`

### `_buildMergingOverlay()`

### `_phoneOwnsCapture(BuildContext context)`

Whether this phone is capturing the live conversation, so it can end it: the conversation holds
a segment this phone captured (a v3 window copies its recordings' segments, ids included).

### `_finishFromRow(BuildContext context)`

Swipe → Finish: the live page's Finish path (one typed outcome), then its result opens. A
failure leaves the row live and says so in a toast.

### `_buildMetaOrStatus(BuildContext context)`

A v3 row that is not done shows one quiet line where its time goes: "Listening · 11m",
"Transcribing…" or "Writing summary…". It cross-fades in place as the conversation moves on.

### `_getConversationDuration(BuildContext context)`

## class `_SwipeDeleteRow extends StatefulWidget`

A conversation card that swipes open to a round red delete button (#20038).

A short swipe leaves the row open with the button showing; tapping it asks [confirm], whose menu
pops from the button. A swipe past [_askAt] of the row's width opens the row and asks straight
away, as the old swipe-to-delete did. Tapping the open card, swiping it back or scrolling the list
closes it. Once [confirm] says yes, the card slides away and [onDeleted] runs.

With [finish] set (the live row this phone captures) the same swipe reveals Finish instead, in
neutral colours: a tap runs it once, and a long swipe only opens the row, never fires it.

## class `_SwipeDeleteRowState extends State<_SwipeDeleteRow> with SingleTickerProviderStateMixin`

### `didChangeDependencies()`

### `didUpdateWidget(_SwipeDeleteRow oldWidget)`

### `dispose()`

### `_onScroll()`

### `_onDragUpdate(DragUpdateDetails details)`

### `_onDragEnd(DragEndDetails details)`

### `_runFinish()`

Finish runs once per tap; the row closes and the outcome says what happened.

### `_ask()`

### `build(BuildContext context)`

## class `ConversationNewStatusIndicator extends StatefulWidget`

## class `MergingIndicator extends StatefulWidget`

Animated merging indicator that pulses to show conversations are being merged

## class `_MergingIndicatorState extends State<MergingIndicator> with SingleTickerProviderStateMixin`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

## class `LockedConversationRun extends StatelessWidget`

Two or more locked rows in a row on the free plan: one frosted card holding all of them, with a
single usage action instead of one per row. A lone locked row stays a
[ConversationListItem] with its own [OmiLockedPreview].

### `_openUsage(BuildContext context)`

### `build(BuildContext context)`

## Functions

### `conversationRowTitle(BuildContext context, ServerConversation conversation)`

The row title for a conversation (hub audit #21): its title, else its transcript text (legacy
rows the server left untitled), a recording date/time when neither exists, and
"Discarded · 12s" for a discarded one (its words go in [conversationSnippet]).

### `initState()`

### `dispose()`

### `build(BuildContext context)`
