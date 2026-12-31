# `VoiceTypingChatRecordPolicy.swift`

<small>`FloatingControlBar/VoiceTyping/VoiceTypingChatRecordPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/VoiceTypingChatRecordPolicy.swift)</small>

## enum `VoiceTypingChatRecordPolicy`

Whether a delivered dictation also enters Omi's chat context.

By the time this is asked the text has already been typed into the focused
app, so the only remaining question is what the turn does to the chat
transcript. Silent Type answers "nothing": dictation stays a typing tool and
never becomes chat history.

The two consequences travel together deliberately. A native source (terminal
OCR) is reserved under `voice:<uuid>` at turn start and is bound to the
journal row that records the turn; when there is no such row, the
reservation must be fenced instead, or a late extraction callback can invent
an admission for a turn that was never written.

## struct `Decision : Equatable`
