# `chat_content_block.dart`

<small>`backend/schema/chat_content_block.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/chat_content_block.dart)</small>

## class `TextContentBlock extends ChatContentBlock`

## class `ToolCallContentBlock extends ChatContentBlock`

## class `ThinkingContentBlock extends ChatContentBlock`

## class `DiscoveryCardContentBlock extends ChatContentBlock`

## class `QuestionCardOption`

## class `QuestionCardContentBlock extends ChatContentBlock`

## class `TaskCardContentBlock extends ChatContentBlock`

## class `GoalLinkContentBlock extends ChatContentBlock`

## class `CaptureLinkContentBlock extends ChatContentBlock`

## class `ConversationLinkActionItem`

## class `ConversationLinkContentBlock extends ChatContentBlock`

## class `MemoryLinkContentBlock extends ChatContentBlock`

## class `CitationContentBlock extends ChatContentBlock`

## class `AgentSpawnContentBlock extends ChatContentBlock`

## class `AgentCompletionContentBlock extends ChatContentBlock`

## enum `EditReceiptTargetKind`

What an `editReceipt` changed. A kind this client does not know decodes to
[unknown]: the receipt still shows its summary and can still be undone, but
it has no destination to open.

### `fromWire(String? value) => switch (value)`

## enum `EditReceiptAction`

### `fromWire(String? value) => switch (value)`

## class `EditReceiptContentBlock extends ChatContentBlock`

A receipt for a change a chat agent made to the user's data (a renamed
task, a deleted memory, …), with an optional server-side undo
(`POST /v1/chat/receipts/{receiptId}/undo`).

## class `UnknownContentBlock extends ChatContentBlock`

A block type this client does not know. Kept so the message keeps rendering
its synthesized fallback text instead of silently losing content.

## Functions

### `decodeList(List<Map<String, dynamic>> raw)`

Decodes a raw wire array, dropping malformed entries.

### `tryDecode(Map<String, dynamic> raw)`

### `_decodeQuestionCard(Map<String, dynamic> raw, String id)`

### `_decodeEditReceipt(Map<String, dynamic> raw, String id)`

### `_decodeRecommendedActionItems(Object? value)`

### `_string(Map<String, dynamic> raw, String camel, [String? snake])`

### `_int(Map<String, dynamic> raw, String camel, [String? snake])`
