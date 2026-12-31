# `VoiceTypeCommandParser.swift`

<small>`FloatingControlBar/VoiceTyping/VoiceTypeCommandParser.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/VoiceTypeCommandParser.swift)</small>

## enum `VoiceTypeCommandParser`

Decides whether a push-to-talk utterance is a *typing* command — "type <text>" —
and extracts the text to be typed.

The parser runs on partial transcripts too (a mid-hold probe hears the first
seconds of the turn), so it is deliberately tri-state. Committing to "not a
type command" on a fragment would reject the feature outright (`"Ty"`
arrives before `"Type hello"`), and committing to "is a type command" on a
bare `"type"` would hijack a turn that turns out to be `"typescript
generics, explain them"`. Only a wake word followed by a word boundary, which
no longer wake word could still absorb, is decidable.

## enum `Decision : Equatable`
