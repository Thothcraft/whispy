# `UsageLimitPopupView.swift`

<small>`UsageLimitPopupView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/UsageLimitPopupView.swift)</small>

## struct `UsageLimitPopupView : View`

Modal overlay shown when the user hits a free-tier usage cap
(transcription minutes, monthly chat/floating-bar messages, etc).

Rendered as a `.overlay` on `DesktopHomeView.mainContent` so it appears
above every page. The user can dismiss it with the X button or by clicking the
dim outside the card; clicking "Upgrade" navigates to Settings → Plan & Usage.
