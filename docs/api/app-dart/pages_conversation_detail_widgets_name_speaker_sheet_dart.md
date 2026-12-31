# `name_speaker_sheet.dart`

<small>`pages/conversation_detail/widgets/name_speaker_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/name_speaker_sheet.dart)</small>

## class `NameSpeakerBottomSheet extends StatefulWidget`

## class `_NameSpeakerBottomSheetState extends State<NameSpeakerBottomSheet>`

### `_loadRecordingLines()`

### `setState(()`

### `setLoading(bool value)`

### `setAllowSave(bool value)`

### `setSelectedPerson(String personId)`

### `setSelectedPersonName(String name)`

### `_personFrequencies()`

### `_recordSpeakerLabelUsage(String personId)`

Best-effort recency tracking for the picker sort; never blocks or fails
the speaker save.

### `initState()`

### `dispose()`

### `build(BuildContext context)`

### `_buildHeader()`

### `_validateNewPersonName(String value, List<Person> people, String userName)`

### `_startCreatePersonWithName(String name, List<Person> people, String userName)`

Switches to the new-person input with [name] prefilled, running the same
duplicate/own-name validation as typing it by hand.

### `_buildNewPersonInput(List<Person> people, String userName)`

### `_buildPersonSearchField()`

### `_buildPersonSelector(List<Person> ppl, String userName)`

### `_reject(SpeakerRejection kind)`

### `_buildRejections(List<Person> people)`

The answers that only say the label is wrong. "Not Me" / "Not <name>" appear when this line
carries that label; "Not a Person" is always there (a TV, a voice assistant).

### `_buildUntaggedSegments()`

### `_buildSaveButton()`

## Functions

### `_normalizeForSearch(String value)`
