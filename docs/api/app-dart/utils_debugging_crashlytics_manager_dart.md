# `crashlytics_manager.dart`

<small>`utils/debugging/crashlytics_manager.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/debugging/crashlytics_manager.dart)</small>

## class `CrashlyticsManager`

### `CrashlyticsManager()`

### `applyBuildProvenanceKeys()`

Attach git SHA / build number so a Crashlytics issue resolves to a
commit. Safe to call only after [Firebase.initializeApp].

### `identifyUser(String email, String name, String userId)`

### `logInfo(String message)`

### `logError(String message)`

### `logWarn(String message)`

### `logDebug(String message)`

### `logVerbose(String message)`

### `setUserAttribute(String key, String value)`

### `unawaited(FirebaseCrashlytics.instance.setCustomKey(key, value).catchError((Object _)`

### `setEnabled(bool isEnabled)`

### `getNavigatorObserver()`
