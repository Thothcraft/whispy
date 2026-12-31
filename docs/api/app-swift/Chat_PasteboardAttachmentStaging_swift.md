# `PasteboardAttachmentStaging.swift`

<small>`Chat/PasteboardAttachmentStaging.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/PasteboardAttachmentStaging.swift)</small>

## enum `PasteboardAttachmentStaging`

The ⌘V path from "content on the system pasteboard" to "a chat attachment",
the paste counterpart of the drag path (`ChatAttachmentDropHandler`) and the
screen-frame staging path (`RecentScreenFrameStaging`).

Copied files stage through `ChatAttachment.from(url:)` exactly as dragged
ones do — the source file belongs to the user and is never deleted by the
app. Image bytes with no file behind them (a screenshot copied to the
clipboard) enter through an app-owned temp file, so the same lifecycle that
deletes a staged screen frame deletes a pasted shot that never got sent.
