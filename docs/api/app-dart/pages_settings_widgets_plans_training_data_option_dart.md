# `training_data_option.dart`

<small>`pages/settings/widgets/plans/training_data_option.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/plans/training_data_option.dart)</small>

## class `TrainingDataOptionCard extends StatelessWidget`

The "Get free unlimited access" card in the plans sheet, for the training-data program.

Approved or pending members open the program page; everyone else starts the opt-in with
[onOptIn].

### `build(BuildContext context)`

## class `TrainingProgramPage extends StatefulWidget`

The training-data program page (omi.me/training) in a web view, with a load-failure state.

## class `_TrainingProgramPageState extends State<TrainingProgramPage>`

### `initState()`

### `setState(()`

### `_load()`

### `build(BuildContext context)`

## class `_TrainingDataOptInDialog extends StatefulWidget`

## class `_TrainingDataOptInDialogState extends State<_TrainingDataOptInDialog>`

### `build(BuildContext context)`

## Functions

### `showTrainingDataOptInDialog(BuildContext context)`

Explains the training-data program and asks for an explicit agreement. Resolves `true` only
when the reader ticked the agreement and chose Submit Request.
