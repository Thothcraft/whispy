# `staleCleanup.ts`

<small>`main/assistants/goals/staleCleanup.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/goals/staleCleanup.ts)</small>

## type `StaleGoal =`

The fields cleanup needs from an active goal.

## type `StaleCleanupDeps =`

Injected side-effects, so the decision is unit-testable without network.

## type `StaleCleanupResult =`

Ids of the goals deleted this run.

## Functions

### `parseUpdatedAt(value: unknown)`

### `listActiveGoals(session: BackendSession)`

Real listGoals: GET /v1/goals/all → active goals. Fails open to [].

### `deleteGoalOnBackend(session: BackendSession, id: string)`

Real deleteGoal: DELETE /v1/goals/{id}. Throws on non-OK so the id is kept.
