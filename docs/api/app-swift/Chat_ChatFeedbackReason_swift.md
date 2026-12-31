# `ChatFeedbackReason.swift`

<small>`Chat/ChatFeedbackReason.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatFeedbackReason.swift)</small>

## enum `ChatFeedbackReason : String, CaseIterable, Identifiable, Sendable`

Why a user gave a thumbs-down.

The raw values match the backend `FeedbackReason` enum. The first five are
the reasons the mobile client has always sent, so desktop and mobile chat
feedback land in the same buckets in the daily report. The remaining five
are desktop-only, for proactive-notification cards (focus/insight/task/
memory) — a distinct taxonomy from a chat answer's, kept separate rather
than folded into the mobile five so neither set is diluted by the other's.
Adding a case here without adding it to `backend/models/feedback.py` will
be rejected by the API as invalid.
