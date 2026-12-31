# `DictationPolisher.swift`

<small>`FloatingControlBar/VoiceTyping/DictationPolisher.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/DictationPolisher.swift)</small>

## enum `DictationPolisher`

The judgement half of dictation cleanup: a small, fast model rewrites the
transcript into what the user would have typed.

Speech and writing differ in ways no rule catches — "meet at three, no,
four" means four; "new paragraph" is a blank line, not two words; an email
address is spelled out loud and written as one token. This is the layer
that made Wispr-style dictation feel accurate rather than transcribed, and
it is the reason the turn waits for the key to come up: the model needs the
whole utterance to know what the speaker meant.

It is also the layer most able to do damage, so its output is *accepted*,
never trusted: `accept` refuses anything that is not recognisably the same
text, and the caller keeps the formatter's version on any refusal, failure,
or timeout. Offline it does not run at all.

## enum `Policy : Equatable`

Whether a transcript still needs the judgement that only the polisher
can provide. The local formatter is deliberately not treated as a
replacement for this decision: only the finite safe-utterance set can
bypass the model.

## struct `Context : Equatable`

## enum `PolishError : Error`
