# `EscapeKeyHandler.swift`

<small>`MainWindow/EscapeKeyHandler.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/EscapeKeyHandler.swift)</small>

## struct `OverlayModalEscapeCatcher : View`

## enum `EscapeKeyPriority : Int, CaseIterable`

Declaration order is the priority order: `dispatchEscape` walks `allCases` **backwards**, so the
last case declared gets first refusal and the first case declared is the fallback nobody else
wanted.

## struct `EscapeKeyHandler : NSViewRepresentable`

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: EscapeKeyHandlerView, context: Context)`

## class `EscapeKeyHandlerView : NSView`

## class `WindowEscapeKeyMonitor`

### `register(window: NSWindow, priority: EscapeKeyPriority = .content, action: @escaping () -> Bool)`

### `unregister(_ id: UUID)`

### `dispatchEscape(in window: NSWindow?)`

## extension `View`

### `onEscapeKey(priority: EscapeKeyPriority = .content, _ action: @escaping () -> Bool)`
