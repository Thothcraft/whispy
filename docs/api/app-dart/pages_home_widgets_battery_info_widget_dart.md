# `battery_info_widget.dart`

<small>`pages/home/widgets/battery_info_widget.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/widgets/battery_info_widget.dart)</small>

## class `BatteryInfoWidget extends StatefulWidget`

## class `_BatteryInfoWidgetState extends State<BatteryInfoWidget>`

### `build(BuildContext context)`

## class `_SyncRing extends StatelessWidget`

The quiet sync indicator: a thin ring circles the device glyph while offline sync or
processing runs. No words on the pill; the device page says what is happening.

### `build(BuildContext context)`

## class `_DevicePill extends StatelessWidget`

A 36pt header pill inside a 44pt target, announced as one button (device details / connect).

### `build(BuildContext context)`

## class `HomeRecordButton extends StatefulWidget`

Circular phone-mic record button shown to the right of the home chat bar.
Tap starts/stops recording; long-press opens the record options sheet (phone call). The options
are announced as the long-press action, and a one-time tip points them out after the first
recording.

## class `_HomeRecordButtonState extends State<HomeRecordButton>`

### `_showRecordOptions(BuildContext context)`

### `_maybeShowOptionsTip(BuildContext context)`

Once, after the first recording stops: say that holding the button offers more ways to record.

### `_callInProgress(BuildContext context)`

### `_pendantHasCapture(CaptureProvider capture)`

The pendant is recording (or paused) in realtime mode: explain, and let the user choose.
A Transcribe Later pendant is excluded — its capture can't be taken over at all, so it
falls through to the refusal feedback rather than offering a choice that would fail.

### `_showPendantListening(BuildContext context)`

### `_startRecording(BuildContext context)`

### `_startPhoneRecording(BuildContext context)`

### `build(BuildContext context)`

## class `SlashLinePainter extends CustomPainter`

### `paint(Canvas canvas, Size size)`

## class `RecordOptionsSheet extends StatelessWidget`

Ways to record, opened by holding the home record button. Shown in the shared sheet shell.

### `build(BuildContext context)`

## class `_RecordOption extends StatelessWidget`

### `build(BuildContext context)`

## class `BatteryGlyph extends StatelessWidget`

A small horizontal battery: outline, nub and a fill proportional to [level]. Neutral unless
[critical], when the fill is red.

## class `_BatteryGlyphPainter extends CustomPainter`

### `paint(Canvas canvas, Size size)`

## class `PendantListeningSheet extends StatelessWidget`

Shown when the phone record button is tapped while the pendant is recording: Omi records from
one source at a time, so the phone offers to take over (the pendant pauses and resumes after),
a call (the pendant pauses during it), or to leave the pendant as it is.

### `build(BuildContext context)`
