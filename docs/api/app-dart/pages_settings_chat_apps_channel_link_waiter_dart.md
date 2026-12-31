# `channel_link_waiter.dart`

<small>`pages/settings/chat_apps/channel_link_waiter.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/chat_apps/channel_link_waiter.dart)</small>

## mixin `ChannelLinkWaiter <T extends StatefulWidget> on State<T>, WidgetsBindingObserver`

Waits on a connect sheet for the backend to record a new link for [channel].

The link is made outside the app (Telegram's Start, a text to Omi), so the sheet re-reads the
links every [interval] and whenever the app returns to the foreground, until a link for the
channel appears that was not there when waiting began, or the proof expires.

### `initState()`

### `dispose()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_scheduleCheck()`

### `stopWaiting()`

### `checkForLink()`
