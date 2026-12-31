# `conversation_summary_generation.dart`

<small>`pages/conversation_detail/conversation_summary_generation.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/conversation_summary_generation.dart)</small>

## enum `SummaryTemplatesLoad`

Where a template list fetch stands. [failed] is distinct from an empty [loaded] list.

## enum `SummaryFailureKind`

Why the last summary request on a conversation produced no summary.

## class `SummaryFailure`

## mixin `ConversationSummaryGeneration on ChangeNotifier`

Summary-generation state of the conversation detail page: the template lists (with load
states and stale-response guards), the last failed summary request, the saved default template
and which summary source the Summary tab shows. ConversationDetailProvider mixes it in.

### `setPreferredSummarizationApp(String appId)`

### `loadPreferredSummarizationApp()`

### `trackLastUsedSummarizationApp(String appId)`

### `getLastUsedSummarizationAppId()`

### `getLastUsedSummarizationApp()`

### `dismissSummaryFailure()`

Hides the failure card (the reader acknowledged it).

### `clearSettledSummaryFailure(ServerConversation fresh)`

### `resetSuggestedSummaryApps()`

### `getDisplayedSummarySelection()`

The summary the Summary tab shows: the source the reader picked (a chip, or the one a
reprocess just wrote) while the conversation still has it, else [ConversationSummarySelection.select].

### `showSummarySource(ConversationSummarySelection selection)`

Shows [selection]'s source on the Summary tab.

### `showRequestedSummarySource(String conversationId, String? appId)`

### `fetchAndCacheEnabledConversationApps()`

Fetches and caches enabled conversation apps, keeping [enabledTemplatesLoad] current. A failed
read keeps whatever was cached and reports [SummaryTemplatesLoad.failed]; it is never an empty
list. Preserves locally added apps that may not yet be returned by the API.

### `fetchAndCacheSuggestedApps()`

Fetches and caches the open conversation's suggested apps, keeping [suggestedTemplatesLoad]
current. A response for a conversation the page no longer shows is dropped.

### `findAppById(String? appId)`

Finds an app by ID from cached apps

### `enableApp(App app)`

Enables an app and updates the cached enabled apps list
Returns true if successful, false otherwise

### `addToEnabledConversationApps(App app)`

Adds an app to the cached enabled conversation apps list
Used when a new app is created and installed from the quick template creator

### `isSuggestedAppAvailable(String appId)`

Checks if a suggested app is available/enabled for the user

### `rememberDefaultSummaryTemplateAppId(String? appId)`

Saves the default locally (the sheet's initial choice on this device) and on the server, which
owns what automatic processing runs: a template is set as the preferred app, Omi clears it.
Resolves whether the server stored it; the local choice is kept either way.

### `setDefaultSummaryTemplateAppId(String? appId)`

## Functions

### `conversationHasRequestedSummary(ServerConversation conversation, String? appId)`

Whether [conversation] carries the summary a reprocess asked for: the template's non-empty
result when [appId] is set, otherwise a non-empty Omi summary — the compatibility overview or
the rendered sections, which is exactly what [ConversationSummarySelection.firstParty] accepts.
A template result never stands in for Omi's own: a stale stored one would read as success.

### `fetchInstalledSummaryApps()`

Installed summary templates that work on conversations; throws when the list cannot be read.

### `fetchConversationSuggestedSummaryApps(String conversationId)`

Templates the server suggests for one conversation; throws when the list cannot be read.
