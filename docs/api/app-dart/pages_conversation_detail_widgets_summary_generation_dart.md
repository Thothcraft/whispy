# `summary_generation.dart`

<small>`pages/conversation_detail/widgets/summary_generation.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/summary_generation.dart)</small>

## class `_OmiMark extends StatelessWidget`

The Omi mark drawn on the primary pill, in the pill's label colour.

### `build(BuildContext context)`

## class `_SummaryCard extends StatelessWidget`

A rounded card on [OmiColors.surface1] that the summary states share.

### `build(BuildContext context)`

## class `SummaryEmptyState extends StatelessWidget`

"Not summarized yet": one primary action that summarizes straight away (with Omi, or the saved
default template) and one way to the template sheet, then the first line of the transcript.

### `build(BuildContext context)`

## class `SummaryTranscriptExcerpt extends StatelessWidget`

"From the transcript": the conversation's first line, so the reader sees what Omi will
summarize, with a link to the whole transcript.

### `initials(String name)`

### `build(BuildContext context)`

## class `SummaryGeneratingState extends StatelessWidget`

The one progress surface while a summary is being written: "Summarizing with <source>…" over
a skeleton of the summary it will replace.

### `build(BuildContext context)`

## class `SummaryFailureCard extends StatelessWidget`

Why the last summary request produced nothing, with what to do next.

### `build(BuildContext context)`

## class `SummarySourceChips extends StatelessWidget`

The summaries this conversation holds, on top of the one shown: Omi's own and each template's,
the shown one filled; tapping another shows it, and "+" opens the template sheet.

### `build(BuildContext context)`

## Functions

### `summarySourceName(ConversationDetailProvider provider, String? appId, AppLocalizations l10n)`

The name a summary source goes by: Omi for its own summary ([appId] null), otherwise the
template's name.

### `resolvedDefaultSummaryTemplateId(ConversationDetailProvider provider)`

The saved "Make this my default" template, when it still resolves to an app.

### `startSummary(ConversationDetailProvider provider, String? appId)`

Starts a summary with [appId]'s template, remembering a template as last used. Null is Omi:
the request forces Omi's own notes, so a server preferred template never runs in its place.
