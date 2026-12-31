# `episode_page.dart`

<small>`pages/episodes/episode_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/episode_page.dart)</small>

## class `EpisodePage extends StatelessWidget`

A closed occasion, from the moment it ends: the same page while its notes are being written
(Summary and Transcript tabs, then a page of sections). Its summary/tasks/moments are the live
page's own content blocks; its members use the existing conversation detail and hydration path.

### `_currentPendingMembers(BuildContext context, Set<String> initialIds)`

Read current stores at the action boundary. A card/owner replacement or any
settled/hidden state removes a recording from this aggregate immediately.
Conflicting snapshots only narrow a destructive scope; they never expand it.

### `_delete(BuildContext context, List<ServerConversation> displayedMembers)`

### `_openMoment(BuildContext context, EpisodeMoment moment, List<ServerConversation> members)`

A moment opens in its conversation's transcript, at the moment.

### `build(BuildContext context)`

## class `_OpenCompose extends StatefulWidget`

The page's first frame asks the server for the episode once. A late episode's compose
starts on that read, and the provider folds the composed copy back into the page.

## class `_OpenComposeState extends State<_OpenCompose>`

### `initState()`

### `dispose()`

## class `_ProcessingBody extends StatelessWidget`

While the notes are being written: the card says so, tasks already read as tasks, and the
recordings behind it open on the Transcript tab.

### `build(BuildContext context)`

### `ConversationDetailTabs(controller: DefaultTabController.of(context), onTap: (_)`

## class `_ProcessingSourceLinks extends StatefulWidget`

Compact cards omit owner membership. Resolve owners only after this page is
opened, and use the result for navigation only, never pending/Delete scope.

## class `_ProcessingSourceLinksState extends State<_ProcessingSourceLinks>`

### `didChangeDependencies()`

### `_load(EpisodeProvider? provider)`
