# `home_provider.dart`

<small>`providers/home_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/home_provider.dart)</small>

## class `HomeProvider extends ChangeNotifier`

### `_decodeLanguages(String raw)`

### `HomeProvider()`

### `clearUserData()`

### `_onFocusChange()`

### `_onConvoSearchFocusChange()`

### `showNewestOnHome()`

Home's list at its newest row. A finished capture uses it, so the row it made is on screen when
the reader goes back, not somewhere below (C13).

### `setIndex(int index)`

### `toggleConvoSearchBar()`

### `hideConvoSearchBar()`

### `setIsLoading(bool loading)`

### `setSpeakerProfile(bool? value)`

### `setupHasSpeakerProfile()`

### `showLanguageDialogIfNeeded(BuildContext context)`

Opens the language picker once per session when no language is saved.
The sheet is closable; closing it keeps the default language and this
does not reopen it on the next Home rebuild.

### `getLanguageName(String code)`

### `setUserPeople()`

### `dispose()`
