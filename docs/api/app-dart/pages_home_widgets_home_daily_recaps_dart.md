# `home_daily_recaps.dart`

<small>`pages/home/widgets/home_daily_recaps.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/widgets/home_daily_recaps.dart)</small>

## class `HomeDailyRecaps extends StatefulWidget`

The Daily Recaps row at the top of Home: a header with View All and the latest recaps as
horizontally scrolling cards. Hidden entirely once loaded with no recaps.

## class `HomeDailyRecapsState extends State<HomeDailyRecaps> with WidgetsBindingObserver`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `initState()`

### `dispose()`

### `refresh()`

Reloads the row (pull-to-refresh on Home). A failed read keeps the cards already shown.

### `_refreshRecaps()`

### `setState(()`

### `_buildRecaps(BuildContext context)`

### `_dropRecap(String id)`

A deleted recap leaves the row and the bell: the latest remaining recap is what counts.

### `_openAll()`

### `_card(BuildContext context, DailySummary summary)`

## class `_RecapCardPlaceholder extends StatelessWidget`

### `build(BuildContext context)`
