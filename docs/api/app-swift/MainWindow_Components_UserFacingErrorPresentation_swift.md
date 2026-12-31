# `UserFacingErrorPresentation.swift`

<small>`MainWindow/Components/UserFacingErrorPresentation.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/UserFacingErrorPresentation.swift)</small>

## enum `UserFacingErrorPresentation`

Maps transport and system failures into concise copy for non-chat UI.

Chat and agent transcripts deliberately keep their richer error context. This
mapper is only for app chrome outside active chat and agent transcripts, such
as dashboards, pages, sheets, and alerts, where a raw server detail or
decoding failure is distracting and unhelpful.

## enum `Context`
