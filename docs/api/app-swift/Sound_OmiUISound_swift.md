# `OmiUISound.swift`

<small>`Sound/OmiUISound.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Sound/OmiUISound.swift)</small>

## enum `OmiUICue : String, CaseIterable, Sendable`

What the interface just did, not which file plays.

Call sites name the moment; the mapping to an effect lives here alone, so retuning the palette
is one edit rather than a search across the app.

## class `OmiUISoundService`

### `allows(_ cue: OmiUICue)`

Whether `cue` would be heard right now, and why it would not. Pure; `play` is this plus the
side effects.

### `play(_ cue: OmiUICue)`

Fires `cue` unless a gate or the coalescing window stops it. Never blocks: the gates are
arithmetic and the playback is handed to the audio queue.

## enum `OmiUISound`
