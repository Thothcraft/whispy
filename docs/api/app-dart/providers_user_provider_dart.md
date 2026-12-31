# `user_provider.dart`

<small>`providers/user_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/user_provider.dart)</small>

## class `UserProvider with ChangeNotifier`

### `clearUserData()`

### `_getMigrationItemName(String type)`

### `initialize()`

### `_preloadFromCache()`

### `_syncToCache()`

### `_loadPrivateCloudSyncStatus(int generation)`

### `_loadTranscriptionPreferences(int generation)`

### `_loadTrainingDataOptIn(int generation)`

### `optInForTrainingData()`

### `updateSingleLanguageModeLocally(bool value)`

Update local cached state without making an API call.
Used when the backend has already set the value (e.g., after language change).

### `setSingleLanguageMode(bool value)`

### `updateTranscriptionVocabulary(List<String> vocabulary)`

### `_loadVocabularyBeforeEdit()`

A save replaces the whole list on the server, so an edit must start from
the server's list rather than the cached copy left by a failed load. Loads
it if needed; returns false, and nothing is saved, while it can't be read.

### `addVocabularyWords(List<String> words)`

### `removeVocabularyWord(String word)`

### `setPrivateCloudSync(bool value)`

### `updateUserGeolocationIfNeeded(Map<String, dynamic> data)`

### `getMigrationCountFor(String targetLevel)`

### `updateDataProtectionLevel(String targetLevel)`

### `_finalize(String targetLevel)`

## Functions

### `dataProtectionLevelLabel(AppLocalizations l10n, String level)`

The user-facing name of a data protection level id from the backend
(`enhanced`, `e2ee`). An unknown id is shown as-is rather than hidden.
