# `goals_widget.dart`

<small>`pages/conversations/widgets/goals_widget.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/goals_widget.dart)</small>

## class `GoalsWidget extends StatefulWidget`

Multi-goal widget supporting up to 3 goals with minimalistic UI

## class `GoalsWidgetState extends State<GoalsWidget> with WidgetsBindingObserver`

### `initState()`

### `refresh()`

### `dispose()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_loadEmojis()`

### `setState(()`

### `_saveEmojis()`

### `_getSmartEmoji(String title)`

### `_getGoalEmoji(String goalId)`

### `addGoal()`

### `_editGoal(Goal goal)`

### `_saveGoal(Goal? existingGoal, String title, double current, double target, String? emoji)`

Resolves false when the save failed; the sheet then stays open (ux-contract §17.3).

### `_deleteGoal(Goal goal)`

Immediate with Undo (D5); the emoji is forgotten once the delete commits.

### `_rawNum(double v)`

### `_getColor(double progress)`

Colour carries state only: on track (green), under way (amber), not started (grey).

### `build(BuildContext context)`

### `_buildGoalItem(Goal goal, bool isLast)`

### `_updateGoalProgressUI(Goal goal, double newValue)`

### `_saveGoalProgress(Goal goal, double newValue)`

Saves where the drag ended. A failed save puts the slider back and says so, with Try Again
(ux-contract §17.4).

## Functions

### `goalSliderDivisions(double targetValue)`
