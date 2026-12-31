# `FindCommandRouter.swift`

<small>`MainWindow/Components/FindCommandRouter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/FindCommandRouter.swift)</small>

## enum `FindCommandPriority : Int, Comparable`

Which ⌘F registration wins when several share a window. Declaration order is priority order.

## enum `FindCommandPolicy`

Which key events are ⌘F. Pure so a test can hold it.

## class `FindCommandRouter`

### `unregister(_ id: UUID)`

### `dispatchFind(in window: NSWindow?)`

## extension `View`

### `onFindCommand(priority: FindCommandPriority = .page, perform: @escaping @MainActor () -> Void)`

⌘F in this window runs `perform` while this view is mounted and no higher-priority field claims it.

## class `FindCommandAnchorView : NSView`

### `updatePriority(_ newValue: FindCommandPriority)`

## Functions

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: FindCommandAnchorView, context: Context)`
