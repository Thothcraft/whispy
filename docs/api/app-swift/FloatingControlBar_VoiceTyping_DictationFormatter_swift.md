# `DictationFormatter.swift`

<small>`FloatingControlBar/VoiceTyping/DictationFormatter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/DictationFormatter.swift)</small>

## enum `DictationFormatter`

The deterministic half of turning a transcript into text worth pasting.

This runs on every dictation, online or not, and it is deliberately
conservative: it removes only what is never wanted in written text (spoken
fillers) and repairs what removing them leaves behind (doubled spaces,
stranded commas) or what a recognizer never wrote in the first place (a
capital at the start of each sentence, the pronoun "I"). Everything that
needs judgement —
self-corrections, spoken formatting commands, how a number or an email
address is written — belongs to `DictationPolisher`, which can be skipped
when there is no network without leaving the text broken.
