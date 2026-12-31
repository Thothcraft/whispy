# `ChatProvider+VideoAttachments.swift`

<small>`Providers/ChatProvider+VideoAttachments.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatProvider+VideoAttachments.swift)</small>

## extension `ChatProvider`

Chat video attachments: a clip is sampled on device (frames + audio) and uploaded to
`/v2/files/video`, so the whole file never leaves the Mac.

### `uploadVideoAttachment(id: String, url: URL, fileName: String, appId: String?)`
