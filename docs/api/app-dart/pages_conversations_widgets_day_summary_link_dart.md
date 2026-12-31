# `day_summary_link.dart`

<small>`pages/conversations/widgets/day_summary_link.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/day_summary_link.dart)</small>

## class `DaySummaryHeader extends StatefulWidget`

A finished day's label on the v3 Home: "Yesterday ›". A tap opens that day's summary; the
server returns the stored one or writes it. Today has no link, since its summary would repeat
the rows under it.

## class `_DaySummaryHeaderState extends State<DaySummaryHeader>`

### `_open()`

### `build(BuildContext context)`

## Functions

### `daySummaryFailureMessage(BuildContext context, ApiProblem problem)`

The same copy the recap recovery action uses for the date-based create endpoint.
