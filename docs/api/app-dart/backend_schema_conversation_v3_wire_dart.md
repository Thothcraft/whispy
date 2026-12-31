# `conversation_v3_wire.dart`

<small>`backend/schema/conversation_v3_wire.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/conversation_v3_wire.dart)</small>

## class `ConversationsLiveRead`

`GET /v1/conversations/live`. [v3] is the per-user switch; [conversation] is the conversation in
progress, or null.

### `fromGeneratedWireJson(Map<String, dynamic> json)`

The live row is checked against the generated compact-row contract before it becomes a
[ServerConversation].

## class `SummarySection extends SummaryStreamEvent`

One summary section, as markdown.

## class `SummaryDone extends SummaryStreamEvent`

The stored summary. A summary that was already fresh arrives as this event alone.

## class `SummaryInProgress extends SummaryStreamEvent`

Another writer holds the summary: poll the conversation instead.

## class `SummaryFailed extends SummaryStreamEvent`

## Functions

### `parseSummaryFrame(String frame)`

Parses one frame of the summary stream. Null for keep-alive and comment frames.
