# `NotchSystemControlsView.swift`

<small>`FloatingControlBar/NotchSystemControlsView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/NotchSystemControlsView.swift)</small>

## struct `NotchSystemControlsView : View`

The control cluster revealed on the trailing side of the notch hover surface.

Shows what Omi is looking at right now and lets the user cut its two inputs — screen
and audio — without going to the menu bar. Those are the same two toggles the status
item owns; both surfaces route through `SystemCaptureControls` so the paywall and
permission gates cannot drift between them.

The third control hides the notch itself. It is the same durable preference as the
"Show floating bar" switch in Settings — the notch stays hidden across launches until
the next Push-to-Talk press or the switch brings it back — so it must go through the
caller's hide path rather than merely ordering the window out.
