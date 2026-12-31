# `DashboardViewModel.swift`

<small>`MainWindow/Dashboard/DashboardViewModel.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Dashboard/DashboardViewModel.swift)</small>

## class `DashboardViewModel : ObservableObject`

### `loadDashboardData()`

### `loadCachedDashboardData()`

### `resetSessionState()`

### `refreshGoals()`

Refresh goals with 30-second debounce (for app lifecycle events)

### `toggleTaskCompletion(_ task: TaskActionItem)`

### `createGoal(title: String, goalType: GoalType, targetValue: Double, unit: String?)`

### `updateGoalProgress(_ goal: Goal, currentValue: Double)`

### `updateGoal(_ goal: Goal, title: String, currentValue: Double, targetValue: Double)`

### `deleteGoal(_ goal: Goal)`
