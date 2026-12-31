# `VoiceTypeAudioTrim.swift`

<small>`FloatingControlBar/VoiceTyping/VoiceTypeAudioTrim.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/VoiceTypeAudioTrim.swift)</small>

## enum `VoiceTypeAudioTrim`

Trims the quiet lead-in from a push-to-talk buffer before it is decoded.

A hold starts at key-down, not when the user speaks, so a locked turn can
open with seconds of room tone. The recognizer decodes that silence into
invented words rather than an empty string, which corrupts the wake-word
check at the start of the turn.
