# `APIKeyService.swift`

<small>`APIKeyService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/APIKeyService.swift)</small>

## enum `BYOKProvider : String, CaseIterable`

Fetches API keys from the backend at runtime instead of bundling them in the app.
Developer overrides (set in Settings) take precedence over backend-provided keys.

Also hosts the Bring-Your-Own-Key (BYOK) free-plan flow: when the user supplies
their own OpenAI, Anthropic, Gemini, and Deepgram keys, the app sends them along
with every request and the backend skips subscription billing. Keys live in
UserDefaults (reusing the existing dev-override AppStorage pattern); the backend
only ever sees SHA-256 fingerprints for state tracking.

NOTE: Deepgram, Gemini, Anthropic keys are NO LONGER fetched from the backend —
they are proxied server-side (issues #5861, #6594).
Firebase and Calendar keys are still served via /v1/config/api-keys.
Keys that participate in the BYOK free-plan flow.

## enum `BYOKLLMProvider : String, CaseIterable, Identifiable`

## enum `BYOKOwnerResetReason : String, Codable`

## struct `BYOKOwnerResetNotice : Codable, Equatable`

## class `APIKeyService : ObservableObject`

### `startFetchingKeys()`

Start fetching keys in the background. Callers can await via waitForKeys().

### `waitForKeys()`

Wait for keys to be loaded. Returns immediately if already loaded.
If no fetch is in-flight, starts one (handles app-restart-while-signed-in case).
A previously failed fetch clears fetchTask, so Calendar/Chat callers can retry without restarting.

### `fetchKeys()`

Fetch keys from the backend. Call after Firebase auth is ready.

### `clear()`

Clear all keys (e.g. on sign-out)

### `reconcileBYOKActivation()`
