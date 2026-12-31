# `chat_apps_drawer.dart`

<small>`pages/chat/widgets/chat_apps_drawer.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/chat_apps_drawer.dart)</small>

## class `ChatAppsDrawer extends StatelessWidget`

The chat's app picker, opened from the chat header.

Top to bottom: pick who you chat with (Omi or an enabled chat app), "Enable Apps" to add more,
and — at the bottom, away from the everyday actions — Clear Chat. Each app that is not the
current one has a labelled "Disable {app}" control; it disables the app everywhere, with Undo.

### `build(BuildContext context)`

### `choose(String id)`

## class `_AppRow extends StatelessWidget`

### `build(BuildContext context)`

## class `ChatAppAvatar extends StatelessWidget`

A chat app's round avatar (24 pt).

### `build(BuildContext context)`

## class `ChatOmiAvatar extends StatelessWidget`

Omi's own avatar (24 pt), matching [ChatAppAvatar].

### `build(BuildContext context)`
