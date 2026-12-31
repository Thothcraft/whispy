# `speaker_tag_outcome.dart`

<small>`pages/conversation_detail/widgets/speaker_tag_outcome.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/speaker_tag_outcome.dart)</small>

## class `SpeakerTagOutcome`

What tagging a person came to: how many lines got the name, whether Omi learned the voice, and
whether the same voice is waiting in earlier conversations.

## class `SpeakerTagOutcomeController extends ChangeNotifier`

Follows one tag until the server says what teaching the voice came to. Teaching runs after the
label is saved, so the person is re-read a few times; a tag that is still pending when the
reads run out is shown as "not learned yet" (the server retries when the conversation ends).

### `dismiss()`

### `removeMatch(api.PersonVoiceMatch match)`

Drops matches the user has answered in the review sheet.

### `_schedule(int generation, int attempt)`

### `_poll(int generation, int attempt)`

### `_settle(int generation, String state)`

### `dispose()`

## class `SpeakerTagOutcomeCard extends StatelessWidget`

The card above the transcript after a person is tagged: what the tag did, whether the voice was
learned, and a way to label the same voice in earlier conversations.

### `build(BuildContext context)`

## class `_OutcomeRow extends StatelessWidget`

### `build(BuildContext context)`
