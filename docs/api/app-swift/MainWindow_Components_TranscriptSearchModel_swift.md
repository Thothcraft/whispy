# `TranscriptSearchModel.swift`

<small>`MainWindow/Components/TranscriptSearchModel.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/TranscriptSearchModel.swift)</small>

## struct `TranscriptSearchModel : Equatable`

Find-in-transcript: which segments contain the query, where, and which match is current.

A value type so the matching and the "N of M" stepping are testable without a view. Matching is
case- and diacritic-insensitive ("cafe" finds "Café"), non-overlapping, and in transcript order
across every speaker. A blank query matches nothing.

### `ranges(inSegment id: String)`

Every match inside one segment, in reading order. Empty (and free) while there is no query.

### `currentRange(inSegment id: String)`

The current match, when it falls inside this segment.

## struct `Match : Equatable`
