# `ChatComposerReference.swift`

<small>`Chat/ChatComposerReference.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatComposerReference.swift)</small>

## struct `ChatComposerReference : Identifiable, Equatable, Sendable`

A source selected for the next main-chat turn. Unlike a file attachment, a
reference has no upload lifecycle: it is a small, removable composer chip
that the next query can use as typed context.

## enum `Kind : String, Equatable, Sendable`

## struct `ChatComposerReferenceState : Equatable, Sendable`

Pure staging semantics for the composer reference row. Keeping this
reducer independent from `ChatProvider` makes the no-submit/preserve-draft
contract directly testable without constructing the network-backed provider.
