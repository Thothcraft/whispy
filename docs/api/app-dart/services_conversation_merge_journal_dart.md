# `conversation_merge_journal.dart`

<small>`services/conversation_merge_journal.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/conversation_merge_journal.dart)</small>

## class `ConversationMergeJournal`

A persistence adapter for IDs only, never transcripts or audio. Account and
API origin are explicit so a backend switch cannot adopt another journal.

### `load()`

### `save(Iterable<PendingConversationMerge> pending)`
