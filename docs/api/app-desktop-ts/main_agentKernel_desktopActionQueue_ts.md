# `desktopActionQueue.ts`

<small>`main/agentKernel/desktopActionQueue.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/desktopActionQueue.ts)</small>

## interface `DesktopActionQueueItem`

## interface `QueueDispatchInput`

## interface `QueueRunInput`

## interface `QueueArtifactDeliveryInput`

## interface `QueueCandidateInput`

## interface `QueueOverrideInput`

## interface `BuildDesktopActionQueueInput`

## Functions

### `item(input: Omit<DesktopActionQueueItem, 'itemId'>)`

### `compareQueueItems(left: DesktopActionQueueItem, right: DesktopActionQueueItem)`

### `runRecencyMs(run: QueueRunInput)`

### `visibleGoalsOverlap(left: QueueRunInput, right: QueueRunInput)`

### `visibleGoalTokens(run: QueueRunInput)`

### `normalizeGoalToken(token: string)`
