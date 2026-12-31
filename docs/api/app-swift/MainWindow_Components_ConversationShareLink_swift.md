# `ConversationShareLink.swift`

<small>`MainWindow/Components/ConversationShareLink.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ConversationShareLink.swift)</small>

## enum `ConversationShareLinkFeedback : Equatable`

Transient user-facing feedback for the "copy share link" affordance.

Minting a conversation share link is not a plain read: the backend flips the
conversation's visibility to "shared" before the `https://h.omi.me` URL
resolves (`APIClient.getConversationShareLink`). The copied confirmation
therefore has to disclose who can open the link. The wording lives here so
every surface (conversation detail, meeting-notes chat card) discloses the
same thing.

## enum `ConversationShareLinkAction`

## struct `ConversationShareLinkButton : View`

The 28pt header-toolbar control for copying a conversation share link.

Minting the link sets the conversation's visibility to shared, so the
transient confirmation says who can open it instead of reading as a plain
copy. The message renders as an overlay anchored under the glyph so the
header row never reflows and neighboring titles are never crushed while
feedback shows.
