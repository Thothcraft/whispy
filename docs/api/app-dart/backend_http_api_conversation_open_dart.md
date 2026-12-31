# `conversation_open.dart`

<small>`backend/http/api/conversation_open.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/conversation_open.dart)</small>

## class `ConversationOpenFound extends ConversationOpen`

## class `ConversationOpenGone extends ConversationOpen`

The server answered 404: the conversation is gone.

## class `ConversationOpenLocked extends ConversationOpen`

The server answered 402: the conversation exists but needs a plan to open.

## class `ConversationOpenUnreachable extends ConversationOpen`

No answer, or one that could not be read: offline, a timeout or a server error. Try Again helps.

## Functions

### `openConversationById(String conversationId)`

Reads through the typed boundary (`ConversationApi.byId`) and keeps its classification: 404 is
gone, 402 is locked, and every other failure (transport, server, decode, auth) is unreachable.

### `conversationOpenFrom(ApiResult<ServerConversation> result) => switch (result)`
