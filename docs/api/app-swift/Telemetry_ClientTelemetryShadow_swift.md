# `ClientTelemetryShadow.swift`

<small>`Telemetry/ClientTelemetryShadow.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Telemetry/ClientTelemetryShadow.swift)</small>

## enum `ClientTelemetryShadow`

Replacement observations for the frozen collector. PostHog emission stays at the
existing call sites; this type only adds the shadow copy when the transport flag is on.
