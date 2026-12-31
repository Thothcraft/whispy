# `ChatCitation.swift`

<small>`Chat/ChatCitation.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatCitation.swift)</small>

## struct `ChatCitationReference : Equatable, Sendable`

Durable provenance for an inline answer citation. The numeric marker is presentation; this
canonical reference is what navigation and preview use.

## enum `Kind : String, Equatable, Sendable`

## struct `ChatPromptCitationSource : Equatable, Sendable`

A canonical source admitted directly into the model context before a run exists. Tool-returned
sources use low ordinals assigned by `ChatCitationProvenanceRegistry`; prompt sources use a
disjoint range so both ledgers can be merged safely when the terminal result arrives.

## struct `ChatPromptCitationLedger : Equatable, Sendable`

### `marker(kind: ChatCitationReference.Kind, sourceID: String)`

## enum `ChatCitationMarkup`

### `uniqueBest(in candidates: [(ChatCitationReference, Int)])`

## extension `ChatMessage`

### `apply(_ value: String)`

### `lastNonEmptyText(in range: Range<Int>)`

## actor `ChatCitationProvenanceRegistry`

Per-attempt source ledger. Tool output teaches the model the assigned ordinals; the terminal
result consumes the same ledger and persists the canonical references. Attempt identity prevents
a late or retried tool result from contaminating another answer.

### `consume(runID: String?, attemptID: String?)`

### `peekSnapshot(runID: String?, attemptID: String?)`

Non-destructive read. Truncated tool projections drop the citation guide JSON, so the
in-process ledger is the remaining typed mapping until the turn consumes it.

### `consumeSnapshot(runID: String?, attemptID: String?)`

## struct `Snapshot : Sendable`
