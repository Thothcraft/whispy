# `ClientTelemetryFlags.swift`

<small>`Telemetry/ClientTelemetryFlags.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Telemetry/ClientTelemetryFlags.swift)</small>

## enum `ClientTelemetryFlags`

Transport shadow and PostHog retirement switches for the frozen client collector.

Both default off. A missing PostHog value stays off. Retirement cannot suppress
`desktop_health_event`, screen-task terminals, or Device Disconnected; those stay
until Lane 4 voice-panel and fallback-triage parity plus a live canary receipt.

## enum `ClientTelemetryChannel`

## enum `ClientTelemetryIdentity`
