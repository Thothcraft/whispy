# `STTLanguageCapability.swift`

<small>`AppState/STTLanguageCapability.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/STTLanguageCapability.swift)</small>

## enum `STTLanguageCapability`

Which transcription engine can decode a configured language. Pure policy, no I/O:
`STTSessionState.resolveMode` consults it so a language no on-device model covers goes to
the cloud instead of being force-decoded into another model's vocabulary. Japanese on v3
came back as English/Spanish word salad — v3 has no CJK tokens to emit.

## enum `OnDeviceModel : Equatable, CaseIterable`

On-device Parakeet models (FluidAudio `AsrModelVersion`; mapped in `LocalTranscriptionService`).

## struct `Selection : Equatable`

The selected language, captured once per recording start.
