# `speaker_picker.dart`

<small>`widgets/speaker_picker.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/speaker_picker.dart)</small>

## class `SpeakerPickerCandidate`

One voice-match suggestion the picker lists apart from everyone: [matchLevel] (when the server
ranked it) drives the meter, [pinned] swaps the row icon for a pin.

## class `SpeakerPickerChoice`

What the picker returned: an existing person, a new name, "someone I don't know", the owner
("That's Me") or not a person at all (a TV, a voice assistant).

## class `_SpeakerPicker extends StatefulWidget`

## class `_SpeakerPickerState extends State<_SpeakerPicker>`

### `dispose()`

### `_returnNamed(String rawName)`

A new-person answer goes through here, so a name that belongs to an existing person selects
that person instead of creating a duplicate.

### `_newPerson()`

### `build(BuildContext context)`

## class `_NameDialog extends StatefulWidget`

## class `_NameDialogState extends State<_NameDialog>`

### `dispose()`

### `build(BuildContext context)`
