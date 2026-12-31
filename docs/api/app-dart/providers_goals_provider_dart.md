# `goals_provider.dart`

<small>`providers/goals_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/goals_provider.dart)</small>

## class `GoalWrites`

The goal writes, replaceable in tests. A null (or false) answer is a failed write.

## class `GoalsProvider extends ChangeNotifier`

### `loadGoals()`

Load goals from local storage first, then sync with API

### `_notifyAfterFrame()`

### `_loadFromLocalStorage(int generation)`

### `_syncWithApi(int generation)`

### `_saveToLocalStorage()`

### `clearUserData()`

### `updateGoalProgress(String goalId, double currentValue)`

Update goal progress only

### `deleteGoal(String goalId)`

Delete a goal

### `stageDeleteGoal(String goalId)`

Hides the goal now and holds its server delete until [commitStagedGoalDelete];
[undoStagedGoalDelete] puts it back. Swipe and sheet deletes go through this so they can offer
Undo (D5) — see `deleteGoalWithUndo`.

### `undoStagedGoalDelete(String goalId)`

Restores a goal hidden by [stageDeleteGoal]. False when it was not staged.

### `commitStagedGoalDelete(String goalId)`

Deletes a goal hidden by [stageDeleteGoal] on the server; on failure it comes back.

### `refresh()`

Refresh goals from API

## Functions

### `updateGoalProgressApi(String goalId, double currentValue)`

### `deleteGoalApi(String goalId)`
