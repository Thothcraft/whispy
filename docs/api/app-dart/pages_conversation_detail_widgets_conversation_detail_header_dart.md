# `conversation_detail_header.dart`

<small>`pages/conversation_detail/widgets/conversation_detail_header.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/conversation_detail_header.dart)</small>

## class `ConversationDetailHeader extends StatelessWidget`

The conversation page's header (v3), shared by both tabs so switching between Summary and
Transcript never loses the title or the facts.

The title in large type (tap to rename), then one row of outlined chips: when it started and how
long it ran, and — when they apply — its folder, who spoke and the event's recordings. Visibility
lives in the ⋯ menu ([ConversationVisibilitySheet]).

### `build(BuildContext context)`

### `_titleRow(BuildContext context, ConversationDetailProvider provider, ServerConversation conversation)`

### `_whenChip(BuildContext context, ServerConversation conversation)`

"Today 12:40 PM · 14m": when it started and how long it ran, the list row's length rule. A
linked calendar event shows its logo and opens the event. A v3 conversation still in progress
shows "● Live · 11m" instead: the speech so far, the same length its Home row shows.

### `_attendeeName(String attendee)`

### `_peopleChip(BuildContext context, ServerConversation conversation, String label, List<String> avatars)`

Who spoke: their avatars, overlapping, then "You + 1 other".

### `_showCalendarEvent(BuildContext context, CalendarEventLink calendarEvent)`

## class `_PeopleAvatars extends StatelessWidget`

Overlapping 22 pt circles, the first on top: the first person in the primary ink with a ring of
the page colour, the rest in a quieter grey.

### `build(BuildContext context)`

### `circle(int index)`

## class `_FolderChip extends StatelessWidget`

The conversation's folder; opens the move-to-folder sheet. The folder glyph keeps its colour.

### `build(BuildContext context)`

## Functions

### `show(BuildContext context, ServerConversation conversation)`

### `makePrivate()`

### `choose(BuildContext sheetContext, ConversationVisibility target)`
