# `ChatAttachmentOnlySend.swift`

<small>`Chat/ChatAttachmentOnlySend.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatAttachmentOnlySend.swift)</small>

## extension `ChatProvider`

**A file dropped in with no words is a message.** These are the three decisions an
attachment-only send needs: whether a composer has anything to send, what the user row says,
and what the model is asked. They live beside `attachmentContextPrompt`'s caller in spirit but
outside `ChatProvider.swift`, whose size is capped by the agent-runtime convergence ratchet.
