# `MonitoringTelemetry.swift`

<small>`ProactiveAssistants/MonitoringTelemetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/MonitoringTelemetry.swift)</small>

## enum `MonitoringTelemetry`

Closed, privacy-safe telemetry contract for monitoring session duration.

`Monitoring Started` / `Monitoring Stopped` used to carry zero properties,
so a churn analysis could only proxy "ran Omi" against a start-event
count — it could not tell a 10-minute session from an 8-hour one. This
contract adds the session boundary needed to compute a real runtime dose:
wall-clock duration, active duration with sleep/screen-lock time removed,
and how the session ended.

Payloads carry bounded dimensions only: a UUID session id, numeric
durations, and closed enum strings (`MonitoringStopReason`,
`MonitoringDurationSource`). Never a window title, app name, bundle id,
URL, or file path. Mirrors the allow-list pattern in
`IntegrationNudgeTelemetry` / `IntegrationConnectTelemetry`.
