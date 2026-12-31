# `APIClient+ScreenFrames.swift`

<small>`Services/APIClient/APIClient+ScreenFrames.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+ScreenFrames.swift)</small>

## extension `APIClient`

### `getScreenFrameSettings()`

`GET /v1/screen-frame-egress/settings`. The account-level gate for meeting-note screenshots
(contract §6) — authoritative across every device, unlike the local `UserDefaults` mirror
`MeetingNoteScreenshotsFeature.isEnabled` reads synchronously.

### `updateScreenFrameSettings(enabled: Bool)`

`PATCH /v1/screen-frame-egress/settings`.

### `getConversationScreenFrames(conversationID: String)`

`GET /v1/conversations/{id}/screenshots`. The source of truth for what a note currently
shows — used both for the initial render and to recover from an expired signed URL.

### `deleteConversationScreenFrame(conversationID: String, frameID: String)`

`DELETE /v1/conversations/{id}/screenshots/{frameID}`. Void by design, matching every other
delete on this client (`deleteConversation`, `deleteGoal`, …) — the server may promote
another frame to banner when this one was it, but that is not expressed in a delete
response here. Callers re-fetch with `getConversationScreenFrames` afterward.

## struct `UpdateRequest : Encodable`

## enum `CodingKeys : String, CodingKey`
