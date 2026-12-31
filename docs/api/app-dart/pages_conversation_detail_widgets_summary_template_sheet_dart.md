# `summary_template_sheet.dart`

<small>`pages/conversation_detail/widgets/summary_template_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/summary_template_sheet.dart)</small>

## class `SummaryTemplateSheet extends StatefulWidget`

Body of [showSummaryTemplateSheet].

## class `_SummaryTemplateSheetState extends State<SummaryTemplateSheet>`

### `initState()`

### `dispose()`

### `_onProviderChanged()`

### `setState(()`

### `_appFor(String? appId)`

### `_summarize()`

### `build(BuildContext context)`

### `_dropUnresolvableSelection()`

Marks an inherited selection dead as soon as no offered row backs it, so the check mark
never sits on an invisible source while Summarize still submits its id. The template lists
may still be arriving, so this only judges after they settle; until then the Summarize
button is simply disabled ([_selectionResolves]).

## class `_SectionHeader extends StatelessWidget`

### `build(BuildContext context)`

## class `_TemplateRow extends StatelessWidget`

One selectable source: avatar, name, optional subtitle or tag, and a check when selected.

### `build(BuildContext context)`

## class `_OmiAvatar extends StatelessWidget`

### `build(BuildContext context)`

## class `_AppAvatar extends StatelessWidget`

### `build(BuildContext context)`

## class `_SkeletonRow extends StatelessWidget`

A loading row: visible blocks on the sheet's surface, without a shimmer that freezes.

### `build(BuildContext context)`

## class `_TemplatesLoadError extends StatelessWidget`

### `build(BuildContext context)`

## class `_InlineMessage extends StatelessWidget`

### `build(BuildContext context)`

## class `_LinkRow extends StatelessWidget`

### `build(BuildContext context)`

## Functions

### `showSummaryTemplateSheet(BuildContext context)`

The "Summarize with" sheet: Omi's own summary first (no network needed), the reader's templates,
suggestions for this conversation, then the catalog and the template creator. A tap selects a
row; Summarize runs it and closes the sheet.
