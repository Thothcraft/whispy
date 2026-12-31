# `widgets.dart`

<small>`pages/conversation_detail/widgets.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets.dart)</small>

## class `ConversationTitleField extends StatefulWidget`

The conversation title, edited in place.

Up to three lines at the page's title size, with a Done key; a longer title ends in an ellipsis
until it is edited (a text field would cut it off mid-line); an empty title shows the "Untitled
Conversation" placeholder. The edit is saved when editing ends — Done, or tapping away — and the
outcome is announced ("Saved" / an error that restores the old title). Blank or unchanged text is
not saved.

## class `_ConversationTitleFieldState extends State<ConversationTitleField>`

### `initState()`

### `didUpdateWidget(ConversationTitleField oldWidget)`

### `dispose()`

### `_onTextChanged()`

### `_onFocusChanged()`

### `_save()`

### `_atRestText(String stored)`

### `build(BuildContext context)`

### `_buildField(BuildContext context)`

## class `ReprocessDiscardedWidget extends StatelessWidget`

### `build(BuildContext context)`

## class `SummaryRetryWidget extends StatelessWidget`

"Summary failed" with Retry, for a row the server marked retryable: its summary pass failed on
a transient error, so a reprocess can still succeed. Success replaces the conversation, which
clears the marker and removes this widget.

### `build(BuildContext context)`

### `_build(BuildContext context)`

## class `_SummaryWaitingNotice extends StatelessWidget`

A centred status: the server is still transcribing, so there is nothing to retry. A recording
held by the free allowance adds its one action (Upgrade).

### `build(BuildContext context)`

## class `_SummaryCallToAction extends StatelessWidget`

A centred sentence with one secondary button under it ("Summarize", "Generate Summary").

### `build(BuildContext context)`

## class `AppResultDetailWidget extends StatefulWidget`

## class `_AppResultDetailWidgetState extends State<AppResultDetailWidget>`

### `dispose()`

### `_startEditing(String currentContent)`

### `setState(()`

### `_save()`

### `_buildNoSummaryForApp(BuildContext context)`

### `build(BuildContext context)`

### `_buildEditor(BuildContext context)`

## class `GetAppsWidgets extends StatelessWidget`

### `build(BuildContext context)`

## class `GetGeolocationWidgets extends StatelessWidget`

### `_getShortAddress(BuildContext context, String? fullAddress)`

### `build(BuildContext context)`

## extension `_AppResultDetailWidgetSliver on _AppResultDetailWidgetState`

### `_buildSliver(BuildContext context, String content, ConversationSummarySelection selection)`

### `_buildAppAttribution(BuildContext context, App app)`

The app that wrote this summary, opening its page. Omi's own summary, the built-in template and an
app the catalog no longer knows have nowhere to go, so they show no row; the bottom pill names the source either way.

## Functions

### `conversationDurationLabel(ServerConversation conversation, [AppLocalizations? l10n])`

The detail page's length label: the same rule and format as the conversation list row
([ServerConversation.getDurationInSeconds], [OmiDuration.compact]), so both always agree.
Empty when there is no measurable length.
