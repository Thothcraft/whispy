# `LocalInferenceService.swift`

<small>`LocalInference/LocalInferenceService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/LocalInferenceService.swift)</small>

## enum `LocalInferenceEngineID : String, Sendable, Equatable, CaseIterable`

Engine identifiers the runtime knows how to select.

`makeDefault` selects `.afm` when this Mac can run Apple Foundation Models
and `.localServer` otherwise. `forceLocalInferenceEngine` still pins either
id. There is no cloud case: a missing or failed local engine becomes the
deterministic minimum, never luna.

## struct `LocalInferenceCapabilities : Sendable, Equatable`

## struct `LocalInferenceJSONSchema : Sendable, Equatable`

## struct `LocalInferenceToolSpec : Sendable, Equatable`

## struct `ToolLoopBudget : Sendable, Equatable`

## struct `ToolLoopResult : Sendable, Equatable`

## enum `LocalInferenceError : Error, Equatable`

## protocol `LocalInferenceService : Sendable`

Local LLM execution port. Engines implement this; the runtime selects one
and fail-closes to the deterministic minimum. Tool loops ship as a stub
(TBD-2 / S12) and stay feature-detected per engine.

### `runToolLoop(prompt: String, tools: [LocalInferenceToolSpec], budget: ToolLoopBudget)`

## enum `LocalInferenceGeneration <T: Sendable>: Sendable`

## protocol `LocalInferenceFallbackRecording : Sendable`

## struct `DesktopLocalInferenceFallbackRecorder : LocalInferenceFallbackRecording`

Uses the shared health-event path, which emits one fallback_triggered event
to PostHog on prod/beta as well as the local diagnostic ring. Keep identities
bounded: a mistyped force-engine setting is arbitrary text, not an engine.
