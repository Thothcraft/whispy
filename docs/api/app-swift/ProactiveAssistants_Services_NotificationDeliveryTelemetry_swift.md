# `NotificationDeliveryTelemetry.swift`

<small>`ProactiveAssistants/Services/NotificationDeliveryTelemetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Services/NotificationDeliveryTelemetry.swift)</small>

## enum `NotificationDeliveryTelemetry`

Closed, privacy-safe telemetry contract for a proactive notification that
`NotificationService` dropped because the app was not authorized to show it.

`UNUserNotificationCenter.add(request:)` does not surface an error when
authorization is `.notDetermined` or `.denied` — it silently no-ops. That
silence was the whole bug: 49 macOS users sat at `notDetermined` (never
asked, and — before the onboarding step this file ships alongside — never
asked again) while every proactive notification the app tried to send them
failed with nothing anywhere to say so. This event exists to make that drop
observable, not to fix delivery — the caller does not request permission and
does not change whether `add(request:)` still runs.

Mirrors the `IntegrationConnectTelemetry` / `IntegrationNudgeTelemetry`
contract style: a closed schema, an allow-list filter, bounded enum values
only. `surface` reuses `ProactiveNotificationKind.from(assistantId:)` — the
same closed classification INV-6 chat continuity already derives from
`assistantId` — rather than inventing a second taxonomy for the same string.

## enum `AuthStatus : String, CaseIterable`

Closed projection of `UNAuthorizationStatus`. Never emit the raw
`UNAuthorizationStatus` rawValue — this is the bounded string PostHog sees.
