# `v3_live_placeholder_row.dart`

<small>`pages/conversations/widgets/v3_live_placeholder_row.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/v3_live_placeholder_row.dart)</small>

## class `V3LivePlaceholderRow extends StatelessWidget`

Stands in for the v3 live conversation row while this phone streams a capture the server has not
shown as a window yet: before the first window, or between one window closing and the next
opening. It has the live row's card, tile and breathing dot, so a v3 user sees one presentation
for the whole capture instead of the pendant capture card coming back in each gap. It opens the
live transcript, as the capture card did.

### `build(BuildContext context)`
