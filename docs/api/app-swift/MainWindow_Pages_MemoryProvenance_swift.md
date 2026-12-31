# `MemoryProvenance.swift`

<small>`MainWindow/Pages/MemoryProvenance.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryProvenance.swift)</small>

## struct `MemoryProvenanceFact : Equatable, Identifiable`

One glanceable fact about where a memory came from.

## enum `MemoryProvenance`

Resolves "where this came from" from the fields the memories API actually
sends.

The detail panel used to read `source`, `sourceApp`, `inputDeviceName` and
`confidence`. None of those exist on the server's memory model — they are
desktop-local fields on `ServerMemory` that decode to nil for every synced
memory — so the section rendered as a bare timestamp even for memories whose
origin was well known. What the server does send is the capture device and
an `app:<name>` tag, which is what this resolves first. The local-only
fields stay as fallbacks so a memory captured on this Mac before its first
round-trip still describes itself.
