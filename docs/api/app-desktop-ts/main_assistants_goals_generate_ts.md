# `generate.ts`

<small>`main/assistants/goals/generate.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/goals/generate.ts)</small>

## class `GeminiHttpError extends Error`

## type `GoalSuggestion =`

## type `GoalCandidate =`

## type `CandidateDeps =`

## type `CreateDeps =`

Phase-2 (WRITE) side-effects: create the goal + surface it.

## Functions

### `isTransient(e: unknown)`

### `sleep(ms: number, signal?: AbortSignal)`

### `extractText(json: unknown)`

### `recordAttribution(goalId: string)`

### `notifyNewGoal(title: string, reasoning: string, manual: boolean)`

### `broadcastGoalsChanged()`

Broadcast so any open Goals page re-fetches (mirrors `tasks:changed`).
