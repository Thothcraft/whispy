# `transcription_pending_conversations.dart`

<small>`providers/transcription_pending_conversations.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/transcription_pending_conversations.dart)</small>

## class `TranscriptionPendingConversations`

A short-lived memory of the one server answer the conversation copy itself cannot carry: a
reprocess answered 409 `transcription_pending` (audio past its transcription deadline and never
transcribed). Surfaces that would offer a summary "Retry" for such a row show a plain status
instead, because a summary retry cannot transcribe audio.

Everything else comes from the server copy: a reprocess that answers 200 with Home step
`transcribing` is applied as that copy, and a row whose copy shows the transcript exists (or a
settled Home step, or a retryable summary) is cleared here. The memory also expires after
[ttl], so a stale answer can never hide a retry for long; a later 409 simply records it again.

### `contains(String id)`

### `unmark(String id)`

### `_publish(Map<String, DateTime> next)`

Publishes [next] and arms one timer for its earliest expiry, so surfaces rebuild when an
answer lapses rather than at their next unrelated rebuild.

### `observe(ServerConversation conversation)`

Clears the status when an applied copy proves transcription is no longer pending. A copy with
no Home step and no transcript (the list omits transcripts; the detail copy omits the Home
step) proves nothing, so the status stays.
