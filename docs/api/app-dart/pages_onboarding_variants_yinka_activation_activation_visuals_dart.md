# `activation_visuals.dart`

<small>`pages/onboarding/variants/yinka/activation/activation_visuals.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/yinka/activation/activation_visuals.dart)</small>

## class `OneShot extends StatefulWidget`

Runs [builder] with a 0→1 value once over [duration] (instant under Reduce Motion).

## class `_OneShotState extends State<OneShot> with SingleTickerProviderStateMixin`

### `didChangeDependencies()`

### `dispose()`

## class `NoteCard extends StatelessWidget`

A note card in the app's style: optional emoji + title, then body text.

### `build(BuildContext context)`

## class `TaskRow extends StatelessWidget`

One task row: a round check that fills at [check] (0→1) and the task text.

### `build(BuildContext context)`

## class `WordReveal extends StatelessWidget`

Text that appears word by word as [t] goes 0→1.

### `build(BuildContext context)`

## class `ConfettiPainter extends CustomPainter`

A burst of confetti from the centre: pieces fly out, turn and fade as [t] goes 0→1.

### `paint(Canvas canvas, Size size)`
