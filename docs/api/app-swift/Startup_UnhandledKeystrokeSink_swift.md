# `UnhandledKeystrokeSink.swift`

<small>`Startup/UnhandledKeystrokeSink.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Startup/UnhandledKeystrokeSink.swift)</small>

## class `UnhandledKeystrokeSink : NSResponder`

The last responder in a key-event chain, so an unhandled keystroke ends in silence instead of in
`NSBeep()`.

Typing with no field focused — on Rewind, on Tasks, on the resting Home — sends the key event
down the chain: view → window → window controller → `NSApp` → app delegate. When nothing takes
it, the last responder's `noResponderFor(_:)` runs, and AppKit's implementation of that beeps for
`keyDown`. Nothing else was wrong; the "pop" was purely that the chain had an open end.

SwiftUI owns the main window, its controller, and the delegate it installs ahead of ours, so the
chain cannot be capped by subclassing any of them. Appending one responder after whatever is
currently last is the documented seam: SwiftUI's `onKeyPress` handlers, menu key equivalents,
and focused controls have all already declined by the time an event reaches here, so absorbing
it takes nothing from them. Plain AppKit windows (Feedback, the prompt editors, the onboarding
cinematic) do not drain into `NSApp` at all — their chain ends at the window or its controller —
so `installEverywhere` also caps each window as it becomes key. (`FloatingControlBarWindow`
additionally absorbs in its own `keyDown`, since it acts on Escape and Tab itself.)

Absorbing is the floor. A key that is *typing* is first offered to `StrayTypingRouter`, which
puts it in the field the page means — the search bar, or Chat's composer — so the first letter
you type on a page is the first letter of your search rather than a silent miss.
