# `ChatAttachment.swift`

<small>`Chat/ChatAttachment.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatAttachment.swift)</small>

## struct `ChatAttachment : Identifiable, Equatable`

A user-selected file staged for attachment to a chat message.

Lifecycle:
1. User selects a file (NSOpenPanel or drag-drop) → init with local URL/data.
2. ChatProvider uploads it via APIClient.uploadChatFiles → server fills
`serverId`, `thumbnailURL`, `mimeType`, sets `state = .uploaded`.
3. On send, the first image's raw `data` is passed to the agent bridge as
`imageBase64`; all uploaded `serverId`s are persisted in message metadata
so the bubble can re-render thumbnails after a reload.

## enum `State : Equatable`
