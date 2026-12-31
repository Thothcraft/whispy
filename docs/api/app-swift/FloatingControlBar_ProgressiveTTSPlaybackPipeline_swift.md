# `ProgressiveTTSPlaybackPipeline.swift`

<small>`FloatingControlBar/ProgressiveTTSPlaybackPipeline.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/ProgressiveTTSPlaybackPipeline.swift)</small>

## protocol `ProgressiveAudioPlaying : AnyObject`

### `append(_ data: Data)`

### `finish()`

### `stop()`

## enum `ProgressiveTTSPlaybackError : LocalizedError, Equatable`

## enum `ProgressiveSpeechRemainder`

Converts played media time into a conservative system-voice suffix after a
truncated cloud stream. Five words per media second intentionally skips the
word that may have been in flight at the cut: avoiding repeated speech is
more important than replaying an uncertain boundary word.

## class `ProgressiveTTSPlaybackPipeline`

### `enqueue(_ text: String)`

### `cancel()`
