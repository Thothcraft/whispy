# `share.dart`

<small>`pages/conversation_detail/share.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/share.dart)</small>

## Functions

### `conversationTranscriptFileName(ServerConversation conversation)`

A file name the share sheet and Files can show: the start as YYYY-MM-DD HHMM, then the title,
with nothing a file system refuses.

Built from numbers rather than a locale pattern on purpose: a file name is not shown copy, and
the same stamp in every language keeps exported transcripts sorting by date.
