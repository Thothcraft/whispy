# `AsyncFirstResolved.swift`

<small>`ProactiveAssistants/Core/AsyncFirstResolved.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/AsyncFirstResolved.swift)</small>

## enum `AsyncFirstResolved`

First-result-wins race for awaits that may never return.

`withTaskGroup` cannot bound a non-cooperative child: leaving the group
awaits every child, cancelled or not, so a stalled cancellation-insensitive
call (SCShareableContent resolution is one) blocks the caller indefinitely.
This race resumes on whichever branch finishes first and ABANDONS the
other — the loser keeps running in the background and its result is
dropped. Use only where an orphaned straggler is acceptable.
