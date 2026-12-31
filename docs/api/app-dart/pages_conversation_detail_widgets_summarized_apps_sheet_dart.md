# `summarized_apps_sheet.dart`

<small>`pages/conversation_detail/widgets/summarized_apps_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/summarized_apps_sheet.dart)</small>

## class `SummarizedAppsBottomSheet extends StatelessWidget`

Body of the summary-template picker; present it with [showSummarizedAppsSheet].

### `build(BuildContext context)`

## class `_AppsList extends StatefulWidget`

## class `_AppsListState extends State<_AppsList>`

### `initState()`

### `dispose()`

### `_onProviderUpdate()`

### `setState(()`

### `_fetchApps()`

### `_buildShimmerLoading()`

### `_buildShimmerListItem()`

### `build(BuildContext context)`

### `_handleAppTap(BuildContext context, App app)`

### `_handleUnavailableAppTap(BuildContext context, App app)`

## class `_AppListItem extends StatefulWidget`

## class `_AppListItemState extends State<_AppListItem>`

### `build(BuildContext context)`

### `_showSetDefaultConfirmation(BuildContext context)`

### `_buildListTile()`

### `_buildSubtitle()`

### `_buildTrailingWidget()`

### `_buildLeadingIcon()`

## class `_CreateTemplateListItem extends StatelessWidget`

### `build(BuildContext context)`

## class `_EnableAppsListItem extends StatelessWidget`

### `build(BuildContext context)`

## Functions

### `showSummarizedAppsSheet(BuildContext context)`

Opens the summary-template picker for the conversation on screen: the "Summarize with" sheet
when [SummaryGenerationV2Gate] is on, otherwise the template list.

### `openSummaryTemplateCatalog(BuildContext context)`

Closes the sheet and opens the catalog of summary templates. Everything read from the sheet's
context is read before it closes.

### `openCreateSummaryTemplate(BuildContext context)`

Closes the sheet and opens the quick template creator for the open conversation.
