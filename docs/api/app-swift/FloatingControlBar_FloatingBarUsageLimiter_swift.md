# `FloatingBarUsageLimiter.swift`

<small>`FloatingControlBar/FloatingBarUsageLimiter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarUsageLimiter.swift)</small>

## class `FloatingBarUsageLimiter : ObservableObject`

### `fetchPlan()`

Fetch the user's subscription plan and usage quota from the backend.
Call on app launch, sign-in, and after checkout completes.

### `syncQuota()`

Sync quota from the server, resetting the optimistic delta.

### `applyQuota(_ quota: APIClient.ChatUsageQuota)`

Apply a quota snapshot directly (used by syncQuota and tests).

### `reset()`

Reset all quota state on sign-out so the next user starts clean.

### `recordQuery()`

Record a query. Call after successfully sending a query from the floating bar
OR the main chat page — both surfaces share this pool.
