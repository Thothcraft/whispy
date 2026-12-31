# `message_provider.dart`

<small>`providers/message_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/message_provider.dart)</small>

## class `_ChatTelemetryAttempt`

## class `_FailedReply`

What to send again when the reader taps Try Again on a failed reply.

## class `MessageProvider extends ChangeNotifier with ChatHistoryState`

### `resetChatDraft()`

### `applyChatAtCap(ChatAtCap? state)`

### `_markReplyFailed(ServerMessage message, _FailedReply reply)`

The words Omi already said stay on screen; the failure shows under them with Try Again (H2).

### `updateAppProvider(AppProvider p)`

### `_selectedChatApp()`

### `_registerChatTelemetryAttempt(String messageId, ProductAttempt attempt)`

### `_transferChatTelemetryAttempt(String oldMessageId, String newMessageId)`

### `markChatResultVisible(String messageId)`

Called by the AI message widget after its content has been laid out.
Transport completion alone never counts as a first visible answer.

### `setChatApps(List<App> apps)`

### `removeChatApp(String appId)`

### `fetchChatApps()`

### `setNextMessageOriginIsVoice(bool isVoice)`

### `setIsUploadingFiles()`

### `setMultiUploadingFileStatus(List<String> ids, bool value)`

### `addFiles(List<File> files)`

### `videoPosterFor(File selected)`

The poster frame of a picked video once its upload has finished, else null.

### `isFileUploading(String id)`

### `setSendingMessage(bool value)`

### `setShowTypingIndicator(bool value)`

### `captureImage()`

### `selectImage()`

### `selectFile()`

### `clearSelectedFile(int index)`

### `clearSelectedFiles()`

### `clearUploadedFiles()`

### `clearUserData()`

### `uploadFiles(List<File> files, String? appId)`

### `removeLocalMessage(String id)`

### `addMessageLocally(String messageText)`

### `addMessage(ServerMessage message)`

### `_recordPendantVoiceQuestionDrop(PendantVoiceQuestionDroppedReason reason)`

### `_voiceReplyWithDeadline(File file)`

### `unawaited(iterator.cancel().catchError((Object _)`

### `stopPlayback(VoiceReplyPlaybackInterruptSource source)`

### `flushBuffer()`

### `_chunkFailureClass(ServerMessageChunk chunk) => switch (chunk.errorCode)`

### `_productFailureFor(ChatStreamFailureClass failure) => switch (failure)`

### `retryFailedReply(ServerMessage message)`

Sends the user message behind the failed reply [message] again: the failed reply is removed
and a new one streams in its place. No-op unless [canRetryReply]. The caller owns
[sendingMessage] the same way it does for a normal send.

### `_tryParseQuotaError(String errorText)`

### `sendInitialAppMessage(App? app)`

### `messageSenderApp(String? appId)`

### `dispose()`
