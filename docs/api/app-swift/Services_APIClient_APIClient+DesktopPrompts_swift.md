# `APIClient+DesktopPrompts.swift`

<small>`Services/APIClient/APIClient+DesktopPrompts.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+DesktopPrompts.swift)</small>

## struct `RemotePromptSpec : Decodable, Equatable, Identifiable`

Remote in-app prompt authored on admin.omi.me (`desktop_prompts` in
Firestore) and served by `GET /v2/desktop/prompts`. Adding one needs no
app release — clients poll and render natively.

## enum `CodingKeys : String, CodingKey`

## struct `RemotePromptsResponse : Decodable, Equatable`

## extension `APIClient`

### `getDesktopPrompts(channel: String, build: Int)`
