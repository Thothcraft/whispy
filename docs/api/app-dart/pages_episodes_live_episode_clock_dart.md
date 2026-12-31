# `live_episode_clock.dart`

<small>`pages/episodes/live_episode_clock.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/live_episode_clock.dart)</small>

## class `LiveEpisodeClock extends StatefulWidget`

Refreshes only the live time label, independently of transcript/server updates.
Read the clock on each tick so backgrounding and delayed frames cannot accumulate drift.

## class `_LiveEpisodeClockState extends State<LiveEpisodeClock> with WidgetsBindingObserver`

### `initState()`

### `didChangeDependencies()`

### `_start()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `dispose()`
