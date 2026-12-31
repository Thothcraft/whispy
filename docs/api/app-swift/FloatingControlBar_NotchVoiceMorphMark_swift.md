# `NotchVoiceMorphMark.swift`

<small>`FloatingControlBar/NotchVoiceMorphMark.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/NotchVoiceMorphMark.swift)</small>

## enum `NotchVoiceMorphStage : Equatable`

## enum `NotchVoiceControlPresentation`

The compact, actionable control shown in the notch while a voice turn is
capturing. This is presentation copy only: the tap still routes through
the existing push-to-talk button facade and the reducer remains the owner
of the turn lifecycle.

## enum `NotchVoiceMorphGeometry`

## class `VoiceLevelDisplay`

Turns raw audio levels into full-range display levels at frame rate:
gate (true silence stays zero) → auto-gain (normalize against a slowly
decaying running peak, so normal speech uses the whole visual range no
matter the absolute mic/output scale) → perceptual knee → attack/release
smoothing. A class so a Canvas draw pass can advance it per frame.

### `step(rawLevel: CGFloat, at time: TimeInterval)`

## class `VoiceLevelSmoother`

Frame-rate exponential smoother with asymmetric attack/release, so the
waveform and speaking pulse jump quickly on onset but fall away gently.
A class so a Canvas draw pass can advance it without SwiftUI state churn.

### `step(target rawTarget: CGFloat, at time: TimeInterval)`

## struct `NotchDictationTint : Equatable`

Where the dictation tint is in its life: easing in from the moment the
wake word was heard, easing out from the moment the dictation ended.
Pure, so the transitions and the blend can be tested against a clock.

### `blend(at now: Date, reduceMotion: Bool)`

0 = the dot's own colour, 1 = full red.

## enum `Phase : Equatable`

## struct `NotchVoiceMorphMark : View`
