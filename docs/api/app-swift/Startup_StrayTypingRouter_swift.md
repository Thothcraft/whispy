# `StrayTypingRouter.swift`

<small>`Startup/StrayTypingRouter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Startup/StrayTypingRouter.swift)</small>

## enum `StrayTypingPolicy`

Which key events count as "typing" — the ones a field would want handed to it.

## class `StrayTypingRouter`

### `unregister(_ id: UUID)`

### `route(_ event: NSEvent)`

Takes a key nothing else handled. `true` means a field claimed it and it will be re-sent once
the caret is there; `false` means it is not typing, or there is nowhere for it to go — the
caller swallows it either way.

## enum `Priority : Comparable`

Which registration wins when more than one shares a window. Chat mounts a search bar and the
composer together; the composer is `.primary`. A modal drawn inside the window is `.blocking`:
it wins, and it takes nothing — the key is swallowed rather than aimed at the bar behind it.

## extension `View`

### `straysTypingBlocked()`

While this view is in a window, stray typing in that window goes nowhere. For modals drawn inside
the window, whose controls are the only ones a key should reach.

## class `StrayTypingAnchorView : NSView`

## Functions

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: StrayTypingAnchorView, context: Context)`
