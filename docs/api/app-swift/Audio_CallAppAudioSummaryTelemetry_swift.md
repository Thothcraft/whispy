# `CallAppAudioSummaryTelemetry.swift`

<small>`Audio/CallAppAudioSummaryTelemetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/CallAppAudioSummaryTelemetry.swift)</small>

## struct `CallAppAudioSummary : Equatable, Sendable`

One `Desktop Call App Audio Summary` row: a bundle's counts for one local day.

## enum `CallAppAudioLocalDay`

## enum `CallAppAudioSummaryRanking`

Largest call-like session count first, then bundle id. At most 20 bundles,
and only bundles that had a call-like session that day. Omi's own processes are excluded.

## enum `CallAppAudioSummaryTelemetry`

Bounded payload for `Desktop Call App Audio Summary`. Keys are counts,
buckets, the bundle id, and the local day — nothing user-authored.

## struct `MeetingDetectionEvidence : Sendable`

Bounded on-edge evidence using the same bundle dimension as daily audio summaries.
Never includes window titles, Meet codes, pids, or device identifiers.
