# `MemoryHubPage.swift`

<small>`MainWindow/MemoryHubPage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/MemoryHubPage.swift)</small>

## enum `MemoryAtlasCitationOpen`

## struct `MemoryHubPage : View`

Isolated page content switch — does NOT observe AppState or ViewModelContainer
as @ObservedObject, so pages like TasksPage won't re-render when unrelated
AppState properties (conversations, permissions, etc.) change.
