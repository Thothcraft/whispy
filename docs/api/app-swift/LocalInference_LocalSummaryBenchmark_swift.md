# `LocalSummaryBenchmark.swift`

<small>`LocalInference/LocalSummaryBenchmark.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/LocalSummaryBenchmark.swift)</small>

## enum `LocalSummaryBenchmark`

S12 summarizer-only debug harness. Runs the S10 chunk-map-reduce
summarizer over supplied sessions (live: last K GRDB rows) and writes
schema-validity + timings. Pass `engine=afm` or `engine=local-server` to
pin the runtime; the production default follows AFM availability.

## struct `Session : Sendable, Equatable`

## struct `Report : Codable, Equatable, Sendable`

## struct `Case : Codable, Equatable, Sendable`
