# `GoalsAIService.swift`

<small>`ProactiveAssistants/Assistants/Goals/GoalsAIService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/Goals/GoalsAIService.swift)</small>

## actor `GoalsAIService`

Service for AI-powered goal features using direct Gemini calls

### `normalizeOnboardingGoalInput(_ rawInput: String)`

Normalize free-form onboarding goal input into structured goal fields.
Example: "My goal is 200k users" -> title: "200k users", goalType: .numeric, targetValue: 200000, unit: "users"

### `generateGoal()`

Automatically generate and create a goal based on rich user context

### `getGoalInsight(goal: Goal)`

Get AI-generated actionable insight for achieving a goal

### `extractProgressFromAllGoals(text: String)`

Extract progress for all active goals from text (e.g., after chat or conversation)

### `extractProgress(text: String, goal: Goal, updateIfFound: Bool = true)`

Extract goal progress from text and optionally update via API

## struct `NormalizedGoalInput`

## struct `Response : Codable`

## enum `CodingKeys : String, CodingKey`

## enum `GoalsAIError : LocalizedError`
