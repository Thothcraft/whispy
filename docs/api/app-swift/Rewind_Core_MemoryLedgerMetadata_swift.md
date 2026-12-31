# `MemoryLedgerMetadata.swift`

<small>`Rewind/Core/MemoryLedgerMetadata.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/MemoryLedgerMetadata.swift)</small>

## enum `MemoryLedgerMetadata`

Lossless, deterministic storage helpers for additive ledger fields.

The local mirror deliberately keeps structured values as canonical JSON
strings inside the existing metadata map. This preserves unknown/future
rows without teaching SQLite or released clients a server-owned schema;
consumers must validate the schema and payload before projecting them.

## enum `MemoryLedgerEvidence`

Bounds and canonical serialization for optional memory evidence.

Evidence is useful for audit/review and future local rendering, but this
mirror intentionally has no prompt authority. Invalid, future-shaped, or
oversized payloads become an empty mirror while the memory text remains
readable.
