# `live_episode_visibility.dart`

<small>`pages/conversations/live_episode_visibility.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/live_episode_visibility.dart)</small>

## Functions

### `fillingSeconds(List<PendingWorkItem> pending)`

Conversations offline sync is still adding audio to, with how much: the server's pending sync
jobs that name their target conversation.

### `homeRowFilling(Map<String, int> filling, String rowId, Set<String>? episodeConversationIds)`

What a Home row is still adding: an episode's row adds up its members' sync jobs.
