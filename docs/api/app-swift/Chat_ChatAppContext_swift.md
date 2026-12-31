# `ChatAppContext.swift`

<small>`Chat/ChatAppContext.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatAppContext.swift)</small>

## struct `ChatAppContext : Equatable`

The explicitly selected marketplace app for Main Chat.

App instructions are scoped to the app-specific main-chat surface. They
never become a global ChatProvider prompt and therefore cannot leak into a
floating, onboarding, or task conversation.

### `appending(to baseContext: String?)`
