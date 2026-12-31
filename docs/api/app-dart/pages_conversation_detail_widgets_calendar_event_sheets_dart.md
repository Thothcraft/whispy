# `calendar_event_sheets.dart`

<small>`pages/conversation_detail/widgets/calendar_event_sheets.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/calendar_event_sheets.dart)</small>

## class `CalendarEventPickerSheet extends StatefulWidget`

Body of the link-event sheet (present it with [showLinkEventSheet]).

## class `_CalendarEventPickerSheetState extends State<CalendarEventPickerSheet>`

### `initState()`

### `_loadEvents()`

### `setState(()`

### `_linkEvent(CalendarEventLink event)`

### `_buildShimmerList()`

### `_buildEventTile(CalendarEventLink event, bool isSuggested, bool isLinkingThis)`

### `build(BuildContext context)`

## class `CalendarEventDetailsSheet extends StatefulWidget`

Body of the linked-event sheet (present it with [showCalendarEventDetailsSheet]).

## class `_CalendarEventDetailsSheetState extends State<CalendarEventDetailsSheet>`

### `_shareWithAttendees()`

### `build(BuildContext context)`

## class `_ActionRow extends StatelessWidget`

### `build(BuildContext context)`

## Functions

### `formatAttendeeName(String attendee)`

How a calendar attendee is named on the detail page: the attendee's display name when the
calendar gave one, otherwise the whole local part of the address ("john.doe", not "John.doe"
or just "John").

### `formatAttendeesLabel(List<String> attendees)`

"Ann Lee", "Ann Lee, john.doe", or "Ann Lee, john.doe +3".

### `showLinkEventSheet(BuildContext context)`

Opens the picker that links the open conversation to a calendar event.
