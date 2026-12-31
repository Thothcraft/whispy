# `LegacyVoiceJournalImporter.swift`

<small>`FloatingControlBar/LegacyVoiceJournalImporter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/LegacyVoiceJournalImporter.swift)</small>

## struct `LegacyVoiceJournalCompatibilityMetadata : Equatable`

## struct `LegacyVoiceJournalImportEntry : Codable, Equatable, Sendable`

Decode-only shape for the bounded upgrade import from the retired Swift
voice queue. New voice turns never write this format.

## class `LegacyVoiceJournalImportStore`

### `nextBatch(ownerID: String)`

`nil` means the legacy payload is unreadable; an empty array means there
is no remaining work for this owner.

### `acknowledge(ownerID: String, idempotencyKeys: Set<String>)`
