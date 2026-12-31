# `PollingConfig.swift`

<small>`PollingConfig.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/PollingConfig.swift)</small>

## enum `PollingConfig`

Centralized configuration for event-driven data refresh.
All periodic polling timers have been removed — data refreshes on
app activation (didBecomeActiveNotification) and manual Cmd+R.
