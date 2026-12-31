# `DesktopHomeView.swift`

<small>`MainWindow/DesktopHomeView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/DesktopHomeView.swift)</small>

## enum `PersistedCaptureLaunchPolicy`

Decides whether a persisted capture intent needs its runtime service restored.

Intent is stored independently from the running services. A fresh launch and a
settings sync therefore both need to reconcile the two states instead of using
a one-time readiness check as the source of truth.

## extension `NSHostingView : HostingSizingConfigurable`

## struct `DesktopHomeView : View`

### `visit(_ view: NSView)`

## struct `ConversationsPageHost : View`

Hosts the standalone Conversations page with its own selection state
so tapping a row navigates to the detail view.
