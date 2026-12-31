# `IntegrationConnectTelemetry.swift`

<small>`Integrations/IntegrationConnectTelemetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Integrations/IntegrationConnectTelemetry.swift)</small>

## enum `IntegrationConnectTelemetry`

Closed, privacy-safe telemetry contract for the macOS integration connect
lifecycle (Calendar, Gmail, Apple Notes, Local Files, X, and the memory-log
connectors surfaced on the Apps tab and during onboarding).

This closes the macOS half of a gap the Flutter app already covers: Flutter
emits `Integration Connect Attempted/Succeeded/Failed`
(`app/lib/utils/analytics/analytics_manager.dart`), but the macOS Swift app
emitted nothing for any connector connect/import outcome. The event-name
strings are mirrored **byte-for-byte** so PostHog can aggregate the connect
funnel across iOS/Android/macOS by `integration_name` + build cohort, and
the bounded dimensions mirror the proven macOS `Auth Flow *` contract
(`AuthService.trackAuthFlowEvent`) — stage, classified failure, duration.

Payloads are pure value builders carrying **only** bounded dimensions. They
never include tokens, cookies, OAuth credentials, email/calendar/note
content, account IDs, URL query strings, raw exception text, local file
paths, or browser profile names. `error_class` is always a closed-enum value
derived from the connector-native failure enum
(`GmailFailureClass`/`CalendarFailureClass`/`AppleNotesReaderError.reasonCode`)
or `PostHogManager.diagnosticErrorClass` — never a raw `message`/
`errorDescription`/`localizedDescription`.

`platform`, `app_version`, `app_build`, and `update_channel` are attached
automatically to every captured event by PostHog super-properties registered
once at `PostHogManager.initialize()` (`PostHogManager.swift`). They MUST NOT
be re-added to payloads here — doing so would duplicate the Auth Flow helper's
now-redundant per-event re-addition.

Channel discipline: these are product-funnel events routed through
`AnalyticsManager` → `PostHogManager.track`. They are DISTINCT from
`DesktopDiagnosticsManager.recordFallback` (`desktop_health_event` /
`fallback_triggered`), which is reserved for fail-open resilience. A connect
MODE change (e.g. OAuth↔cookie) additionally calls `recordFallback`; the two
are complementary, not duplicative.

## enum `Surface : String, CaseIterable`

macOS surface that initiated the connect action. Closed set.

## enum `ErrorClass : String, CaseIterable`

Bounded failure classification. Closed set: the union of the
connector-native failure enums (`GmailFailureClass` /
`CalendarFailureClass` raw values, `AppleNotesReaderError.reasonCode`) and
`PostHogManager.diagnosticErrorClass` outputs, so one `error_class`
dimension serves every connector. Do not add cases that cannot occur.
