# `AnalyticsManager+Questions.swift`

<small>`Analytics/AnalyticsManager+Questions.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Analytics/AnalyticsManager+Questions.swift)</small>

## extension `AnalyticsManager`

### `questionAsked(surface: QuestionSurface, source: String, messageLength: Int, attemptID: String?)`

One accepted question, on any surface. Also the single place the
in-app question counter (rating prompt, remote `question_count`
prompts) is advanced, so a voice question counts exactly like a typed one.

### `questionAnswered(surface: QuestionSurface, outcome: QuestionOutcome, attemptID: String?, durationMs: Int?)`

The terminal outcome of a question, joined to `question_asked` by
`attempt_id` where the surface mints one (voice turns; chat attempts).

## enum `QuestionSurface : String, Sendable`

Where a question entered Omi. Coarser than the per-surface `source`
strings so activation can be measured with one event instead of a
union of `Chat Message Sent` and `floating_bar_query_sent`, which
undercounted push-to-talk by half in the 2026-09 activation analysis.

## enum `QuestionOutcome : String, Sendable`

How a question ended. `grounded` means an answer was delivered; the
name is deliberately not "helpful", which no client signal can know.
