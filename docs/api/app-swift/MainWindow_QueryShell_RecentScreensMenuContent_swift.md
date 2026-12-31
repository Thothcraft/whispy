# `RecentScreensMenuContent.swift`

<small>`MainWindow/QueryShell/RecentScreensMenuContent.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/QueryShell/RecentScreensMenuContent.swift)</small>

## struct `RecentScreenFrameRow : Identifiable, Equatable`

One row of the composer's "recent screens" picker: a Rewind frame's
metadata, ready for a menu title. No bytes — a SwiftUI `Menu` builds its
content eagerly, so the picker lists rows and decodes only on stage.

### `menuTitle(now: Date = Date())`

App first — that is what the user recognizes; then an age the reader can
act on. A bare clock time reads "14:32" whether the frame is twenty
minutes or a day old, and the send-time policy refuses frames past the
freshness bound — a person picking from this menu needs to see that
distance, not compute it.

## enum `RecentScreenFrameStaging`

The one staging path from "a Rewind frame's bytes" to "a chat attachment",
shared by the composer's picker and the first-real-app card's handoff.

Frames enter through a temp file and `ChatAttachment.from(url:)` rather
than `ChatAttachment.fromImageData` so the attachment carries a
`localFileURL`: if its upload later fails, the send degrades to local-only
pixels instead of aborting, which is what a data-only attachment's failure
state would do to the whole turn.
