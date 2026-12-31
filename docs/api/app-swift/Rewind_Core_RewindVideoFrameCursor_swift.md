# `RewindVideoFrameCursor.swift`

<small>`Rewind/Core/RewindVideoFrameCursor.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindVideoFrameCursor.swift)</small>

## struct `RewindDecodedFrame : @unchecked Sendable`

One decoded video frame, in the only form that may cross an actor boundary.

`RewindStorage` decodes on its own actor but the timeline draws on the main one, and `NSImage`
is not `Sendable`. The pre-existing way across was to re-encode the decoded frame to JPEG at
quality 1.0 and hand over `Data` — which cost a measured 14.4 ms on *every* load, cache hits
included, to reconstruct pixels the decoder had already produced.

`CGImage` is immutable once created and Core Graphics documents it as such, so the box below is
a genuine `@unchecked Sendable` rather than a silenced warning: there is no mutating API to race
on. The main actor wraps it in an `NSImage` at the point of use.

## class `RewindDecodedFrameBox`

A reference box so decoded frames can live in `NSCache`, which only holds objects.

## class `RewindVideoFrameCursor : @unchecked Sendable`

A sequential decode cursor over one video chunk.

**Why this exists.** A Rewind chunk is inter-frame compressed, so there is no random access to
frame *n*: reaching it means decoding everything before it. The shipped reader opened a fresh
`AVAssetReader` per request and walked from frame 0 every time, which makes a scrub through a
chunk quadratic in its length — the user pays for frame 0 again on every step. Measured on a
real 18-frame 1512×948 chunk, scrubbing the whole thing cost **728 ms (40.5 ms/frame)**.

Keeping the reader alive between requests makes a forward step cost exactly one
`copyNextSampleBuffer()`. The same scrub measured **59 ms (3.3 ms/frame)**, 12.3× faster, and
pixel-identical at every offset. Longer chunks separate the two further, because the cost the
cursor removes is the one that grows.

A backward step, or a step into a different chunk, reopens — there is nothing cheaper available
for either, and reopening is exactly what happens today.

`@unchecked Sendable` because every stored property is touched only from `RewindStorage`'s actor
isolation, which the compiler cannot see. An earlier comment here claimed the type "never crosses
a boundary" — that was wrong, and Xcode 16.4 said so: `open` is a nonisolated `async` factory, so
returning the cursor into the actor *is* a crossing. It is a safe one, because the only reference
at that instant is the one being returned, and from then on the cursor lives as actor state.

### `canServe(videoPath: String, frameOffset: Int)`

Whether this cursor can reach `frameOffset` without reopening.

A cursor is a one-way tape: it can serve any offset at or after the one it is parked on.

### `frame(at frameOffset: Int)`

Decode `frameOffset`, advancing the tape to it.

Returns `nil` when the chunk ends before that offset — which is a real outcome for the chunk
still being written, not an error. The caller retires the cursor and decides whether to reopen.
Synchronous by design: it must not suspend, so a reentrant call on the owning actor cannot
interleave with a half-advanced tape.

### `cancel()`
