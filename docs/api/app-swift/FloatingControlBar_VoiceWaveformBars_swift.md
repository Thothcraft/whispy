# `VoiceWaveformBars.swift`

<small>`FloatingControlBar/VoiceWaveformBars.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceWaveformBars.swift)</small>

## struct `VoiceWaveformBars : View`

Playful, compact mic visualizer shown in the floating control bar while
push-to-talk is active — a few chunky bars that bounce to the user's voice
(HeyClicky-style), replacing the old pulsing red dot.

Animation notes (this is what makes it actually move):
- `TimelineView(.animation)` is the clock. The Canvas closure **uses
`timeline.date`** every frame (via `model.advance(to:)`) so SwiftUI treats
the drawing as changed each tick and redraws — without referencing the
per-frame date the Canvas is cached and freezes (the original bug).
- We read `AudioLevelMonitor.shared.microphoneLevel` (one RMS scalar, ~5 Hz)
each frame and spring the bars toward it at 60fps, so 5 Hz data still looks
smooth. Per-bar phase + a center arch make it feel alive, not mechanical.
- `paused: !isActive` stops the loop when PTT isn't listening; the bars are a
live `@State` model (no retained history), so each session starts fresh and
never shows a frozen "last word."

## class `WaveBarsModel`

### `advance(to date: Date, level: CGFloat, active: Bool)`
