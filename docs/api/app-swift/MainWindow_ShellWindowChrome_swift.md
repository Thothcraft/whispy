# `ShellWindowChrome.swift`

<small>`MainWindow/ShellWindowChrome.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ShellWindowChrome.swift)</small>

## enum `ShellWindowChrome`

## enum `Presentation : Equatable, CaseIterable, Sendable`

Whether the shell is a thing you summon onto whatever Space you are on, or a window that owns a
Space of its own.

Behavioural, not cosmetic — the two differ only in how the window joins Spaces. Both stay put
when focus moves elsewhere. See this file's header for why a first run needs the second.

## struct `ShellWindowDragHandle : ViewModifier`

### `body(content: Content)`

## extension `View`

### `shellWindowDragHandle()`

## class `ShellWindowAttachmentView : NSView`

### `reassertIfNeeded(force: Bool = false)`

## struct `ShellWindowAttachment : NSViewRepresentable`

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: ShellWindowAttachmentView, context: Context)`
