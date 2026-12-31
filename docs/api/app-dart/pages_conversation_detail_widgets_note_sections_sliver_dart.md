# `note_sections_sliver.dart`

<small>`pages/conversation_detail/widgets/note_sections_sliver.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/note_sections_sliver.dart)</small>

## class `NoteSectionsSliver extends StatelessWidget`

First-party notes retain section provenance; editing still addresses the complete summary.

Each heading is its own row so the section's sources control sits beside it instead of under
the prose. The row keeps the 44pt touch target with or without the control, so every heading
lines up the same whether or not its section has resolvable sources.

### `build(BuildContext context)`
