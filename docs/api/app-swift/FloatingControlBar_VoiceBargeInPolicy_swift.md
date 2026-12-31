# `VoiceBargeInPolicy.swift`

<small>`FloatingControlBar/VoiceBargeInPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceBargeInPolicy.swift)</small>

## enum `VoiceBargeInPolicy : Sendable`

Pure policy deciding when incoming ambient speech interrupts active voice output.

When the assistant is speaking (proactive advice, voice response, or TTS)
and the user begins speaking, barge-in halts playback immediately so Omi
never talks over the user.
