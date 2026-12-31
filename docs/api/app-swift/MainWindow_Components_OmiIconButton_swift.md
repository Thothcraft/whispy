# `OmiIconButton.swift`

<small>`MainWindow/Components/OmiIconButton.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/OmiIconButton.swift)</small>

## enum `OmiFeedbackTiming`

How long transient feedback stays on screen. One table instead of 1.4 / 1.5 / 1.8 / 2 / 4 / 6 / 12 s
picked per call site.

## enum `OmiIconButtonSize`

## struct `OmiIconButton : View`

An icon-only button. `help` is both the tooltip and the accessibility label.

## struct `OmiIconMenu <Content: View>: View`

An icon-only button that opens a menu. Looks exactly like `OmiIconButton`; no indicator chevron.

## enum `OmiClipboard`

The one clipboard write path for user-initiated copies, so every copy can report whether it
happened.

## struct `CopyButton : View`

An icon button that copies and confirms with a checkmark.

`text` is evaluated on click, so a caller can build an expensive string lazily. Returning `nil`
or empty text shows nothing — the button never claims a copy it did not make.
