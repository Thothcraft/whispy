# `speaker_quick_picker.dart`

<small>`pages/conversation_detail/widgets/speaker_quick_picker.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/speaker_quick_picker.dart)</small>

## class `SpeakerQuickPicker extends StatefulWidget`

"You", then the people already named in this conversation, then the ones named most recently,
then everyone else by name; "Add Person" types a new name. One tap assigns — there is no Save.

### `order(List<Person> people, List<TranscriptSegment> segments, Map<String, int> lastUsedMs)`

The picker's order: in this conversation (most lines first), then most recently used, then
by name.

## class `_SpeakerQuickPickerState extends State<SpeakerQuickPicker>`

### `dispose()`

### `_pick(String personId, String personName)`

### `_newNameProblem(List<Person> people)`

### `build(BuildContext context)`
