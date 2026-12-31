# `speaker_names.dart`

<small>`ui/format/speaker_names.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/format/speaker_names.dart)</small>

## class `SpeakerNames`

The one source of speaker names for a conversation (docs/ux-contract.md §9): transcript
bubbles, the edit-segment and tag-speaker sheets, participant lists, filters, and every copied,
shared or exported transcript.

* the owner → "You" in the app; in exports the owner's given name when set, else "You"
* a speaker assigned to a person → that person's name (the live people list first)
* Omi's own speaker → "Omi"
* anyone else → "Speaker N", where N counts the conversation's anonymous-or-named speakers
1, 2, 3… in order of first appearance. Never a raw diarization id, never a gap: a
conversation whose owner is `SPEAKER_00` reads "You, Speaker 1, Speaker 2", not "Speaker 2,
Speaker 3". Assigning a person to a speaker does not renumber the others.

```dart
final names = SpeakerNames.forSegments(conversation.transcriptSegments, people: people, l10n: context.l10n);
Text(names.forSegment(segment));
```

### `RegExp(r'^(?:Speaker[ _]?|SPEAKER_)\d+$', caseSensitive: false).hasMatch(label))`

### `anonymousName(int speakerId)`

"Speaker N" for a diarized [speakerId], with N from [ordinalFor].

### `denseOrdinals(List<TranscriptSegment> segments)`

Speaker id → dense 1-based number, in order of first appearance, skipping the owner's
segments and Omi.

### `_qualifiedLiveOrdinals(List<TranscriptSegment> segments)`

Allocate at the turn that completes five non-overlapping placed seconds.
A short early voice qualifying later cannot renumber an already qualified voice.

### `_surplusVoices(List<TranscriptSegment> segments, List<Person> people)`

Presentation mitigation only: keep at most seven substantial unknown voices plus Others.
Known people and the owner are never merged. Raw identity remains available for correction.

### `contextFreeL10n()`

Strings for exports built without a `BuildContext`: the app's locale as intl knows it
(`Intl.defaultLocale`, set from the app locale at startup), falling back to English.
