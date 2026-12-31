# `PushToTalkMicButton.swift`

<small>`FloatingControlBar/PushToTalkMicButton.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/PushToTalkMicButton.swift)</small>

## struct `PushToTalkMicButton : View`

The visible push-to-talk affordance shared by the main-window chat composer
and the floating ask bar. Push-to-talk used to be reachable only by holding
a modifier key; this is the clickable equivalent.

It is a trigger, not a capture path. Every click enters the single
`PushToTalkManager` state machine the keyboard shortcut drives, so there is
no second audio lifecycle and no second transcript writer. A click carries
no "hold", so it takes the hands-free lane the double-tap shortcut already
uses: click to start locked listening, click again to send.

**It renders on two grounds that are not the same colour**, and that is what its palette is built
around. The main window's composer is light-pinned glass; the floating ask bar is the notch pill's
black glass. Its first version was drawn in the legacy dark palette — a hardcoded `#FFFFFF`
listening ring and a fixed grey glyph — which compiled, drew, and was invisible in the composer.
Every colour below is either dynamic (`Ink.*`, which resolves against whichever ground it is on)
or a system semantic, so neither call site has to know which surface it is.
