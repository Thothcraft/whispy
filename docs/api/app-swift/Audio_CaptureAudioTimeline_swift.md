# `CaptureAudioTimeline.swift`

<small>`Audio/CaptureAudioTimeline.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/CaptureAudioTimeline.swift)</small>

## struct `CaptureAudioTimeline`

Keeps local ASR's sample clock aligned with a session that survives a closed capture gate.
Gaps contain no synthetic audio. A decode window ends before each gap so speech on its two
sides cannot become one utterance or give pre-gap words a post-gap timestamp.

### `timestamp(at sample: Int, sampleRate: Int)`

### `samplesUntilNextGap(after sample: Int)`
