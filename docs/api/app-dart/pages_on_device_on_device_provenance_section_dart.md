# `on_device_provenance_section.dart`

<small>`pages/on_device/on_device_provenance_section.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/on_device/on_device_provenance_section.dart)</small>

## class `OnDeviceProvenanceChip extends StatelessWidget`

The conversation row's provenance line, or nothing for a conversation Omi Cloud transcribed.

### `build(BuildContext context)`

## class `OnDeviceProvenanceSection extends StatelessWidget`

Top of a conversation's summary when its transcript was made on the phone: where the transcript
and summary were made on one line, and — behind a tap on that line — why, the keep-everything
switch where a summary left the phone, and Redo with Omi Cloud. Nothing for a conversation Omi
Cloud transcribed.

### `build(BuildContext context)`

### `_content(BuildContext context, OnDeviceTranscriptionController controller, OnDeviceProvenance provenance)`

## class `_CollapsibleWhy extends StatefulWidget`

The one-line provenance, collapsed by default: a tap on the line opens the details beneath it.

## class `_CollapsibleWhyState extends State<_CollapsibleWhy>`

### `build(BuildContext context)`

## Functions

### `onDeviceTranscriptOriginLabel(BuildContext context, OnDeviceProvenance provenance)`

"Transcribed on this iPhone" or "Transcribed and summarized on this iPhone".
