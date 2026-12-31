# `OmiQueryDotMark.swift`

<small>`MainWindow/QueryShell/OmiQueryDotMark.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/QueryShell/OmiQueryDotMark.swift)</small>

## enum `OmiQueryMarkMotion`

The mark's two states, and the motion each one is allowed, as plain values.

Split out from the view because the contract worth testing is not "does it look right" but "does
it ask the run loop for anything". A `View` body cannot be asked whether it is about to repaint;
this can be asked whether it hands out an animation at all.

## struct `OmiQueryDotMark : View`

## Functions

### `body(content: Content)`
