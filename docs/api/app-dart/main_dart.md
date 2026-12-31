# `main.dart`

<small>`main.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/main.dart)</small>

## class `MyApp extends StatefulWidget`

## class `_MyAppState extends State<MyApp> with WidgetsBindingObserver`

### `initState()`

### `dispose()`

### `didChangePlatformBrightness()`

### `setState(()`

### `_deinit()`

### `_refreshAccountCutoverThenWakeUploads()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_onAppPaused()`

### `build(BuildContext context)`

## class `CustomErrorWidget extends StatelessWidget`

### `build(BuildContext context)`

## Functions

### `_firebaseOptionsForFlavor()`

Firebase parameters for the current flavor, resolved identically in every engine.

### `_ensureFirebaseApp()`

The single Firebase entry point for every Flutter engine in the app.

See [ensureFirebaseApp] for why `Firebase.apps.isEmpty` was never a valid
guard and why `[core/duplicate-app]` must not kill startup.

### `_firebaseMessagingBackgroundHandler(RemoteMessage message)`

### `_init()`

### `main()`
