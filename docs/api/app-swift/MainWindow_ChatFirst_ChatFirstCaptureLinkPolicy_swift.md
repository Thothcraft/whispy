# `ChatFirstCaptureLinkPolicy.swift`

<small>`MainWindow/ChatFirst/ChatFirstCaptureLinkPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/ChatFirstCaptureLinkPolicy.swift)</small>

## enum `ChatFirstCaptureLinkPolicy`

The cohort Conversations destination is a strict Omi-device archive, not
a general conversation browser. A task can refer to a desktop or phone
conversation too, so the link is present only for the one task provenance
that is known to resolve inside that archive. Unknown provenance fails
closed instead of exposing a misleading destination.
