# `conversation_wal_snapshot.dart`

<small>`services/wals/conversation_wal_snapshot.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/conversation_wal_snapshot.dart)</small>

## class `ConversationWalSnapshot`

An exclusive conversation close admitted by one WAL ledger/account.

Callers can retain this token across asynchronous server responses, but
cannot replace its WAL identities or reuse it in another ledger session.

## extension `_ConversationWalSnapshots on LocalWalSyncImpl`

### `_finalizeAndSnapshotSession(int sessionStartSeconds, String? recordingSessionId)`

### `_enqueueBuffer(()`

### `_stampConversationSnapshot(ConversationWalSnapshot snapshot, String conversationId)`
