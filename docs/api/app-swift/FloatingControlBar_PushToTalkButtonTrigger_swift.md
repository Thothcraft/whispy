# `PushToTalkButtonTrigger.swift`

<small>`FloatingControlBar/PushToTalkButtonTrigger.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/PushToTalkButtonTrigger.swift)</small>

## enum `PushToTalkClickAction : Equatable`

Push-to-talk driven by a click instead of a held shortcut.

This is a trigger, not a capture path: it decides which existing
`PushToTalkManager` transition a click means and then takes it, so a button
enters the exact same state machine, microphone lifecycle, and transcript
writer the keyboard shortcut does.

A click carries no "hold", so it maps onto the hands-free lane the
double-tap shortcut already drives: the first click starts locked listening
and the next click commits the same turn.
What a click on a visible push-to-talk button must do. Derived from the
authoritative reducer phase — never a second lifecycle state of its own.

## enum `PushToTalkButtonState : Equatable`

How a push-to-talk button renders. One projection of the same reducer phase
the floating bar reads, so a composer icon can never disagree with the bar.

## extension `PushToTalkManager`

### `togglePushToTalkFromButton()`

Entry point for a visible push-to-talk button (chat composer, ask bar).

The first click enters locked listening exactly as a double-tap does; the
next click finalizes that turn exactly as a tap while locked does. A
blocked click still reaches `enterLockedListening()`, whose usage-limit
gate posts the same popup the shortcut does — silence is never an option.
