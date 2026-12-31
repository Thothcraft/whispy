# `people_provider.dart`

<small>`providers/people_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/people_provider.dart)</small>

## class `PeopleProvider extends BaseProvider`

### `initialize()`

### `clearUserData()`

### `setPeople()`

### `_setupAudioPlayerListeners()`

### `playPause(int personIdx, int sampleIdx, String fileUrl)`

### `createPersonProvider(String name)`

### `addOptimisticPerson(Person person)`

### `removeOptimisticPerson(String id)`

### `updatePersonProvider(Person person, String name)`

### `deletePersonSample(int personIdx, int sampleIdx)`

### `deletePersonProvider(Person person)`

### `setPinned(String personId, bool pinned)`

### `_applyPinned(String personId, bool pinned)`

### `beginSelection([String? personId])`

### `selectAll(Iterable<String> personIds)`

Selects every listed person except pinned ones, which are deleted one at a time from their page.

### `deselectAll(Iterable<String> personIds)`

### `toggleSelected(String personId)`

### `endSelection()`

### `dispose()`
