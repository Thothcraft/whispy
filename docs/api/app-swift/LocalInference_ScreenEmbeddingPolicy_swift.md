# `ScreenEmbeddingPolicy.swift`

<small>`LocalInference/ScreenEmbeddingPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/ScreenEmbeddingPolicy.swift)</small>

## struct `ScreenEmbeddingPolicy : Sendable, Equatable`

The screen-vector spend boundary. A missing entitlement never authorizes Gemini.

## enum `PlanClass : String, Sendable`

### `recordRoute()`

One route counter through the existing local-inference fallback telemetry.
The discriminator and dimensions are bounded; no frame or query content is accepted.
Emission is process-bounded to decision changes only.

## enum `SearchRoute : String, Sendable`

## enum `Reason : String, Sendable`

## class `ScreenEmbeddingRouteRecorder : @unchecked Sendable`

Process-held last decision. No periodic telemetry and no content-bearing fields.

### `shouldRecord(_ policy: ScreenEmbeddingPolicy)`
