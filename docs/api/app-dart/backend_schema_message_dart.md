# `message.dart`

<small>`backend/schema/message.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/message.dart)</small>

## enum `MessageSender`

## enum `MessageType`

### `valuesFromString(String value)`

## class `MessageConversationStructured`

### `fromJson(Map<String, dynamic> json)`

## class `MessageConversation`

### `fromJson(Map<String, dynamic> json)`

## class `MessageFile`

### `fromJson(Map<String, dynamic> json)`

### `mimeTypeToFileType()`

## class `ChartDataPoint`

### `fromJson(Map<String, dynamic> json)`

## class `ChartDataset`

### `fromJson(Map<String, dynamic> json)`

## class `ChartData`

### `fromJson(Map<String, dynamic>? json)`

### `tryFromJson(Map<String, dynamic>? json)`

### `_hasTypedChartDataShape(Map<String, dynamic> json)`

## class `ServerMessage`

### `fromJson(Map<String, dynamic> json)`

### `fromGeneratedWireJson(Map<String, dynamic> json)`

### `fromResponseJson(Map<String, dynamic> json)`

### `toJson()`

Kept hand-written: emits legacy `from_integration` key (generated uses
`from_external_integration`) and preserves `rawChartData` fallback for
`chart_data` when `chartData` parsing failed.

### `_decodeEvidenceEnvelope(Map<String, dynamic> json, String? metadata)`

Decode only additive evidence fields. A malformed or unknown payload is
treated as absent so released text/chat behavior remains unchanged.

### `_tryEvidenceEnvelope(Object? value)`

### `_decodeContentBlocks(dynamic firstClass, String? metadata)`

### `_mapList(dynamic value)`

### `_tryDecodeJson(String value)`

### `structuredFallbackTextForRawBlock(Map<String, dynamic> block)`

Returns the canonical body fallback for one raw wire block.

A rich block can replace the ordinary message body on clients that know
how to render it. Unrecognised or display-only blocks still need their
synthesized line in that mode; otherwise a mixed turn silently loses
thinking, tool, citation, or future block content.

### `_normalizeWhitespace(String value)`

### `_structuredFallbackText(List<Map<String, dynamic>> blocks)`

### `_textWithStructuredFallback(String text, List<Map<String, dynamic>> blocks)`

### `_blockFallbackText(Map<String, dynamic> block)`

### `value(String camel, [String? snake])`

### `labelled(String label, Iterable<String> details)`

### `areFilesOfSameType()`

### `failedMessage()`

## enum `MessageChunkType`

## class `ServerMessageChunk`

### `failedMessage()`
