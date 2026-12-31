# `capture_conversation_custody.dart`

<small>`services/capture/capture_conversation_custody.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_conversation_custody.dart)</small>

## class `_ConversationClose`

An admitted close owns its audio cut and evidence, even when later conversations finish first.
A capture-session refresh may not revoke this durable work; account retirement may.

### `bind(String? id)`

## extension `_CaptureConversationCustody on CaptureController`

### `_rememberConversationClose(String id)`

### `_resetLiveConversationWindow()`

### `_onConversationProcessingStarted(String id)`

### `_confirmClosedConversation(_ConversationClose admitted, ServerConversation saved)`

### `_confirmMissingConversation(_ConversationClose admitted, String id)`
