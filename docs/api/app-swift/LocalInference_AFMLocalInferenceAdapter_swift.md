# `AFMLocalInferenceAdapter.swift`

<small>`LocalInference/AFMLocalInferenceAdapter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/AFMLocalInferenceAdapter.swift)</small>

## protocol `AFMAvailabilityChecking : Sendable`

Injected availability seam so hermetic tests never touch the on-device model.

### `resolve()`

## enum `AFMModelAvailability : Sendable, Equatable`

## protocol `AFMStructuredGenerating : Sendable`

Injected generation seam. Production talks to `LanguageModelSession`; tests
return canned JSON. The adapter still owns schema parsing and `T` decoding.

### `generateJSON(prompt: String, node: AFMJSONSchemaNode)`

## protocol `AFMContextWindowProviding : Sendable`

Injected window seam. Production reads `SystemLanguageModel.default.contextSize`.

### `liveContextWindowTokens()`

Live on-device window, or `nil` when AFM cannot be queried.

## struct `AFMLocalInferenceAdapter : LocalInferenceService`

Apple Foundation Models adapter for the local-inference port.

`LocalInferenceRuntime.makeDefault` selects this engine when
`AFMAvailabilityChecking` reports `.available`. Pin the other engine with
`OMI_FORCE_LOCAL_INFERENCE_ENGINE` / `forceLocalInferenceEngine`. AFM is a
selection, not a fallback — a failure here becomes the deterministic
minimum, never another engine and never cloud.

### `runToolLoop(prompt _: String, tools _: [LocalInferenceToolSpec], budget _: ToolLoopBudget)`

## struct `AFMSystemContextWindow : AFMContextWindowProviding`

### `liveContextWindowTokens()`

## struct `AFMSystemAvailabilityChecker : AFMAvailabilityChecking`

### `resolve()`

## struct `AFMSystemSession : AFMStructuredGenerating`

### `generateJSON(prompt: String, node: AFMJSONSchemaNode)`
