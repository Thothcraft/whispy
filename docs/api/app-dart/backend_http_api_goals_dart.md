# `goals.dart`

<small>`backend/http/api/goals.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/goals.dart)</small>

## class `Goal`

Goal model

### `toJson()`

## class `GoalHistoryEntry`

Goal progress history entry

## class `GoalSuggestion`

Goal suggestion from AI

## Functions

### `_goalSuggestionJsonWithDefaults(Map<String, dynamic> json)`

### `_goalJsonWithDefaults(Map<String, dynamic> json)`

### `getCurrentGoal()`

Get current active goal (backward compatibility - returns first goal)

### `getAllGoals()`

Get all active goals (up to 4)

### `updateGoalProgress(String goalId, double currentValue)`

Update goal progress only

### `deleteGoal(String goalId)`

Delete a goal

### `suggestGoal()`

Get AI-suggested goal based on user data

### `getGoalAdvice()`

Get AI-generated advice for current goal
