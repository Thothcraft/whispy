# `StallThresholds.swift`

<small>`Chat/StallThresholds.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/StallThresholds.swift)</small>

## struct `StallThresholds : Sendable, Equatable`

Time thresholds the `StallDetector` uses to promote inter-event gaps
and per-tool no-progress gaps between `.running`, `.slow`, and `.stalled`.

Values here are first-pass defaults intended to be tuned later
against real inter-event-gap and per-tool-duration distributions.
The struct is fully `Sendable` + `Equatable` so future tuning is a
trivial constants update with no behavioral churn.
