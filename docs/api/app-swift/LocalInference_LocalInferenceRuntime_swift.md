# `LocalInferenceRuntime.swift`

<small>`LocalInference/LocalInferenceRuntime.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/LocalInferenceRuntime.swift)</small>

## struct `LocalInferenceRuntime : Sendable`

Fail-closed coordinator in front of `LocalInferenceService` engines.

Ladder: selected local engine → retry once → deterministic minimum.
There is no cloud step. A second registered engine is never consulted on
failure (AFM is a selection, not a fallback). Kill switches short-circuit
before any HTTP.

`makeDefault` resolves *which* engine once, at construction:
1. `disableLocalInference` — no engine (handled at dispatch).
2. `forceLocalInferenceEngine` / `OMI_FORCE_LOCAL_INFERENCE_ENGINE` — that id
(overlay at select time; does not rewrite this snapshot).
3. AFM `availability.resolve() == .available` — `.afm`.
4. Otherwise `.localServer` (developer loopback).

Availability is a construction-time snapshot. Apple Intelligence toggling
off later must fail closed on the already-selected engine, not switch to
the other one. `makeDefault` runs per conversation finalization, so a
model that finishes downloading is picked up on the next conversation.

### `selectedContextWindowTokens()`

Window the chunker should honor. `nil` when no engine will run (kill
switch, missing adapter) — the summarizer then makes one fail-closed call.
