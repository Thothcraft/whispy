# `transcription_sections.dart`

<small>`pages/settings/transcription/transcription_sections.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/transcription/transcription_sections.dart)</small>

## class `SttLanguageSection extends StatelessWidget`

The Custom STT provider's language.

By default it follows the primary language (Settings → Language) and is shown read-only with an
Override button. Only an explicit override shows the per-provider picker, with a way back.

### `build(BuildContext context)`

## class `WhisperModelStatus extends StatelessWidget`

On-device Whisper model: ready (with Re-download), downloading (progress and Cancel), or a
Download button.

### `build(BuildContext context)`

## class `CustomSttLogsSection extends StatefulWidget`

The Custom STT log viewer, collapsible, with Copy Logs.

## class `_CustomSttLogsSectionState extends State<CustomSttLogsSection>`

### `build(BuildContext context)`

## class `_LogLine extends StatelessWidget`

### `build(BuildContext context)`

### `final(IconData icon, Color color) = switch (log.level)`

## Functions

### `sttLanguageLabel(String code)`

Sections of the Transcription settings page that carry no page state of their own.
`en (English)` for a provider language code.
