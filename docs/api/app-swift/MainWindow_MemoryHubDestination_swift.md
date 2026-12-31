# `MemoryHubDestination.swift`

<small>`MainWindow/MemoryHubDestination.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/MemoryHubDestination.swift)</small>

## enum `MemoryHubDestination : Int, CaseIterable, Identifiable`

Destinations available from the Memory navigation menu.

## enum `MemoryHubLayoutPolicy`

Shared readable-width contract for Memory surfaces.

Lists stay as calm and scannable as Tasks. A conversation expands only when
its transcript drawer is actually visible and needs the additional space.

## enum `MemoryHubSelectionPolicy`

How a hub selection is applied, per shell.

The chat-first shell keeps a typed route beside the persisted hub destination, so selecting a hub
view has to move both or the shell renders one view while claiming to be on another — which is the
state that made Brain Map unreachable from its Conversations route.
