# `CalendarReaderService.swift`

<small>`CalendarReaderService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/CalendarReaderService.swift)</small>

## struct `CalendarEvent : Identifiable`

## enum `CalendarConnectionStatus : Equatable`

Result of a functional connection probe (philosophy §3/§4). Distinct from a
stored "connected" flag: it reflects what is true *right now*.

## struct `CalendarFetchParameters : Equatable`

## enum `CalendarReaderError : LocalizedError, Equatable`

## enum `CalendarFetchOutcome : Equatable`

The classified outcome of a fetch attempt across all browsers/profiles.

Per `docs/integrations-philosophy.md` §2 (observe → recover, never a script)
and §3 (the UI must reflect reality): we aggregate every browser/profile
attempt instead of surfacing whichever one happened to be tried last, then
classify the failure into an actionable error — never the catch-all
"Network error" that a login problem used to render as.

## struct `CalendarAttempt : Equatable`

One browser/profile attempt, carrying only non-sensitive diagnostics — names,
stages, and reasons, never cookie values (philosophy §7: sanitized traces).

## enum `CalendarFailureClass : String, Equatable`

### `detailFragment(from summary: String?)`

### `asError(summary: String? = nil)`

### `detailOr(_ fallback: String)`

## enum `CalendarOutcomeParser`

Parses the structured JSON the Python helper writes into a classified
outcome. Pure and side-effect free so it can be unit-tested against captured
payloads without a browser or Python (philosophy §7: make the surface
testable).

## actor `CalendarReaderService`

### `hasGoogleGrant()`

Best-effort OAuth completion polling only. Event reads must use the
throwing grant check above, so failures cannot bypass read selection.

### `verifyConnection(userInitiated: Bool = false)`

Lightweight functional probe — does the integration actually work right now?

Per `docs/integrations-philosophy.md` §3/§4, "connected" must mean "verified
recently against the real surface," never a stored latch. Callers use this
to render honest status and to drive self-healing, rather than trusting a
one-time success. It runs the same real fetch path over a tiny window so a
green result guarantees the whole chain (cookies → auth → API) works.

### `synthesizeFromEvents(events: [CalendarEvent])`

Synthesize profile memories and tasks from calendar events.
The prompt and the model live in the backend behind POST /v1/connectors/synthesize;
this only formats the event rows and persists what comes back.

### `saveAsMemories(events: [CalendarEvent], limit: Int? = nil) async -> (saved: Int, failed: Int)`
