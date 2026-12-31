# `conversation_map_page.dart`

<small>`pages/conversations/conversation_map_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/conversation_map_page.dart)</small>

## class `ConversationMapGroup`

## class `ConversationMapPage extends StatelessWidget`

Conversations by place: a static map preview of every cluster anchor (tap
opens the native map app) above a grouped list of the conversations recorded
at each place. Single-conversation places open the conversation directly;
multi-conversation places keep the cluster bottom sheet.

### `_openConversation(BuildContext context, ServerConversation conversation)`

### `_openGroup(BuildContext context, ConversationMapGroup group)`

### `_groupLabel(BuildContext context, ConversationMapGroup group)`

### `build(BuildContext context)`

## Functions

### `buildConversationMapGroups(Iterable<ServerConversation> conversations)`

Builds stable ~100m clusters and drops malformed/missing coordinates without
affecting the surrounding conversation surface.
