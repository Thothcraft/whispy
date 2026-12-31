# `LocalInferenceKillSwitches.swift`

<small>`LocalInference/LocalInferenceKillSwitches.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/LocalInferenceKillSwitches.swift)</small>

## struct `LocalInferenceKillSwitches : Sendable, Equatable`

Operator kill switches for local inference.

Mirrors `OMI_FORCE_PARAKEET_FAIL` / `forceParakeetFail`: each switch is
readable from the process environment **or** the app's UserDefaults.

- `OMI_DISABLE_LOCAL_INFERENCE=1` / `defaults write <bundle> disableLocalInference -bool true`
skips every engine and fail-closes to the deterministic minimum.
- `OMI_FORCE_LOCAL_INFERENCE_ENGINE=<id>` / `defaults write <bundle> forceLocalInferenceEngine -string <id>`
pins the engine. Unknown or unimplemented ids fail closed; they never
fall through to a cloud LLM.
