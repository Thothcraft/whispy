# `VoiceTypeSession.swift`

<small>`FloatingControlBar/VoiceTyping/VoiceTypeSession.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/VoiceTypeSession.swift)</small>

## class `VoiceTypeSession : ObservableObject`

### `begin()`

### `undoLastDictation()`

### `invalidateUndoLastDictation()`

### `claim(transcript: String, lenient: Bool = false)`

### `payload(from transcript: String)`

The text this turn dictates, from its closing transcript, or nil when the
turn is not a dictation.

A turn already claimed reads the transcript leniently: the closing
transcript comes from a different recognizer than the probe that claimed
the turn, and it may spell the wake word differently ("Tie, hello").
Losing the whole dictation over the wake word's spelling would be far
worse than one stray word.

### `noteRelease()`

Records where the paste is aimed. Called at key-up on every route,
before any transcription runs, so the seconds the recognizer takes
cannot move the target.

### `deliver(_ text: String)`

Pastes the dictated text into the app that had focus at release, and
ends the turn. If focus has moved since, the text is copied instead —
the user gets it with one ⌘V rather than finding it in the wrong window.

### `stillOwnsTheSession()`

Whether this call still owns the session, or a turn has begun under it
while the editor was settling.

### `abandon()`

Ends the turn without delivering anything (cancel, error, teardown).

## enum `Completion : Equatable`

What a finished turn delivered. The caller journals the text so the
dictation joins the conversation history; a turn that never dictated has
nothing to record.

## enum `CopyReason : Equatable`

Why a turn ended on the clipboard. The two reasons need different words:
one is a permission the user can turn on, the other is a race with their
own focus that nothing needs fixing for.
