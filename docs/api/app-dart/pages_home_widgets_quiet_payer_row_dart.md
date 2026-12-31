# `quiet_payer_row.dart`

<small>`pages/home/widgets/quiet_payer_row.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/widgets/quiet_payer_row.dart)</small>

## class `QuietPayerRow extends StatefulWidget`

Home's quiet row for a paying monthly reader whose Omi has recorded nothing for 5 days.

Shown only when all hold: a paid monthly subscription with subscription UI allowed and no
payment issue (that row wins); an Omi pendant is paired and not connected; the conversation list
has loaded, unfiltered, and its newest conversation is older than [quietPayerAfter]; and nothing
is being recorded or is on its way to a conversation (live capture, processing, held recordings,
pendant audio waiting to sync). Unknown answers show nothing. The row leaves by itself when a
conversation arrives or the Omi connects. Check opens the device page, the one the Home device
chip opens for a paired Omi.

### `resetSession()`

## class `_QuietPayerRowState extends State<QuietPayerRow>`

### `build(BuildContext context)`

## class `_NothingInFlight extends StatelessWidget`

The second gate, mounted only once the cheap checks pass: anything being recorded or on its way
to a conversation means the reader is not quiet. Only after it clears is the plan interval read.

### `build(BuildContext context)`

## class `_QuietRow extends StatefulWidget`

## class `_QuietRowState extends State<_QuietRow>`

### `initState()`

### `build(BuildContext context)`
