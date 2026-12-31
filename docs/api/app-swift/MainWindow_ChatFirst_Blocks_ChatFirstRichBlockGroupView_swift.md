# `ChatFirstRichBlockGroupView.swift`

<small>`MainWindow/ChatFirst/Blocks/ChatFirstRichBlockGroupView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/Blocks/ChatFirstRichBlockGroupView.swift)</small>

## struct `ChatFirstRichBlockGroupView : View`

The one renderer for the six interactable content-block kinds.

Main chat, the task panel, and the floating/notch surfaces all project the
same journal, so they all render the same cards. This view is what keeps
that literal: each host hands it a grouped block plus the message it came
from, and gets the same control back. A host that "does not opt into rich
controls" used to mean a card silently became `EmptyView` — a turn that read
as an empty reply on one surface and a task you could tick off on another.
