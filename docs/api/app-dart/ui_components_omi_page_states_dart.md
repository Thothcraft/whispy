# `omi_page_states.dart`

<small>`ui/components/omi_page_states.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_page_states.dart)</small>

## class `OmiLoadingState extends StatelessWidget`

First load of a page or section: one regular spinner, optionally with a label
("Loading tasks…").

### `build(BuildContext context)`

## class `OmiEmptyState extends StatelessWidget`

Nothing here yet, or nothing matches the search/filter.

Title is Title Case ("No Tasks Yet", "No Matching Memories"); [message] says what to do next.
[action] is usually a compact secondary [OmiButton] ("Clear Search"), or one compact primary
when the action is how the page gets its first row ("New Memory").

The glyph is either a Material [icon] or any [glyph] widget — for example
`FaIcon(FontAwesomeIcons.key)` when the screen's other controls use FontAwesome. Exactly one of
the two is given; either way it is drawn 40pt in [OmiColors.textTertiary].

### `build(BuildContext context)`

## class `OmiErrorState extends StatelessWidget`

A load failed. Shows what went wrong and a **Try Again** button (compact, secondary).

[message] is the reader-facing reason; [title] is optional ("Couldn't Load Tasks"). When
[onRetry] returns a [Future] the button spins until it completes. Without [onRetry] no button
is drawn — only do that when retrying is impossible.

### `build(BuildContext context)`

## class `_StateLayout extends StatelessWidget`

### `build(BuildContext context)`
