# `DeadlinedOperation.swift`

<small>`FloatingControlBar/VoiceTyping/DeadlinedOperation.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/DeadlinedOperation.swift)</small>

## enum `DeadlinedOperation`

Runs an async operation under a hard deadline and returns the moment the
deadline passes, whether or not the operation has noticed it was cancelled.

A task group races the operation against a sleeper, but the group scope
waits for its cancelled child before returning — and an HTTP call stuck in
a token refresh, or a decoder in the middle of a buffer, is not at a
suspension point that honours cancellation. The dictation caps (12 s for
either recognizer, 6 s for the polisher) are promises to a user watching an
empty caret, so the deadline is enforced here at the boundary: the work is
cancelled and abandoned, and its late result, if any, is dropped.

Cancelling the *calling* task cancels the work and surfaces as
`CancellationError`, never as a timeout, so a superseded turn does not fall
through to a fallback recognizer.

### `settle(_ new: Result<T, Error>)`

### `deliver(to continuation: CheckedContinuation<T, Error>)`

## enum `Failure : Error, Equatable`
