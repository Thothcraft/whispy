# `person_confidence.dart`

<small>`pages/settings/widgets/person_confidence.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/person_confidence.dart)</small>

## class `PersonConfidenceMeter extends StatelessWidget`

## class `VoiceMatchMeter extends StatelessWidget`

## enum `_Effect`

## class `_ConfidenceSheet extends StatelessWidget`

### `add(String code, IconData icon, String Function(int) text, _Effect effect)`

### `build(BuildContext context)`

## class `_EffectLabel extends StatelessWidget`

### `build(BuildContext context)`

### `final(IconData? icon, String text) = switch (effect)`

## Functions

### `confidenceLevel(String band) => switch (band)`

Filled steps of the three-step meter for a server confidence band.

### `confidenceLabel(BuildContext context, String band) => switch (band)`

### `voiceMatchLabel(BuildContext context, int level) => switch (level)`

Voice-match levels on suggestions: 3 close, 2 possible, 1 weak.

### `personReasonLine(BuildContext context, Person person)`

One line under a person's name: why Omi believes it knows this voice, then what it knows of it.

### `showPersonConfidenceSheet(BuildContext context, Person person)`

"Why Likely?": the evidence behind a person's confidence, what each piece is worth in plain words,
and the cheapest way up.
