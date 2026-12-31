# `chat_entrance.dart`

<small>`pages/chat/widgets/chat_entrance.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/chat_entrance.dart)</small>

## class `ChatEntrance extends StatefulWidget`

One timeline for the greeting, suggestions and composer. Ordinary rebuilds never replay it.

## class `_ChatEntranceState extends State<ChatEntrance> with SingleTickerProviderStateMixin`

### `_start()`

### `didChangeDependencies()`

### `didUpdateWidget(ChatEntrance oldWidget)`

### `dispose()`

## class `_ChatTimeline extends InheritedWidget`

## class `ChatRise extends StatelessWidget`

### `build(BuildContext context)`

## class `ChatComposerEntrance extends StatelessWidget`

Animates the existing composer as one stable subtree; its text/focus/voice owners do not change.

## Functions

### `countProgress(double timelineValue)`

The prototype's `1 - (1 - t)^3` count-up from 250 ms through 900 ms.
