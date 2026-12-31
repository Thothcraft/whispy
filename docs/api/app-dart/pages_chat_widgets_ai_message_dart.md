# `ai_message.dart`

<small>`pages/chat/widgets/ai_message.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/ai_message.dart)</small>

## class `AIMessage extends StatefulWidget`

## class `_AIMessageState extends State<AIMessage>`

### `initState()`

### `build(BuildContext context)`

## class `InitialMessageWidget extends StatelessWidget`

### `build(BuildContext context)`

## class `DaySummaryWidget extends StatelessWidget`

### `build(BuildContext context)`

### `splitMessage(String message)`

### `daySummaryMessagesList(String text)`

## class `NormalMessageWidget extends StatefulWidget`

## class `_NormalMessageWidgetState extends State<NormalMessageWidget>`

### `initState()`

### `setState(()`

### `dispose()`

### `build(BuildContext context)`

### `omiSelectionMenuBuilder(context, selectableRegionState, (text)`

## class `MemoriesMessageWidget extends StatefulWidget`

## class `_MemoriesMessageWidgetState extends State<MemoriesMessageWidget>`

### `initState()`

### `setState(()`

### `dispose()`

### `build(BuildContext context)`

### `omiSelectionMenuBuilder(context, selectableRegionState, (text)`

### `_openCitedConversation(int index, MessageConversation citation)`

### `tryDecodeText(String text)`

## class `_ThinkingLine extends StatelessWidget`

The app icon or integration logo, then the shimmering "thinking" text, while a reply streams.

### `build(BuildContext context)`

## class `ChatActivitySteps extends StatelessWidget`

What Omi did for a reply, the way Granola shows it: while the reply works, one quiet line per
tool step with the current step shimmering; once the answer starts, the steps fold into one
line naming the last step. Any line opens the Activity sheet with the whole timeline.

### `build(BuildContext context)`

## class `_ChatStepLine extends StatelessWidget`

One step: its app or integration glyph, its words, and a chevron to the Activity sheet.

### `build(BuildContext context)`

## class `ChatActivityTimeline extends StatelessWidget`

The body of the Activity sheet, public for the visual audit.

### `build(BuildContext context)`

## class `_TimelineRow extends StatelessWidget`

### `build(BuildContext context)`

## class `_ChartShimmer extends StatelessWidget`

Placeholder where a chart will appear while the reply that draws it is still streaming.

### `build(BuildContext context)`

## class `InitialOptionWidget extends StatelessWidget`

### `build(BuildContext context)`

## class `ChatReplyError extends StatelessWidget`

A reply that failed: a localized reason and Try Again, which sends the user's message again.

### `build(BuildContext context)`

## Functions

### `parseAppIdFromThinking(String thinkingText)`

Parse app_id from thinking text (format: "text|app_id:app_id")

### `getThinkingDisplayText(String thinkingText)`

Get the display text from thinking (removes app_id suffix if present)

### `_getIntegrationLogoPath(String thinkingText)`

Get the integration logo path for a thinking text, if applicable

### `_getThinkingIcon(String thinkingText)`

Get the fallback icon for thinking text (used when no integration logo)

### `isConversationSourceEvidence(ChatEvidenceReferenceKind kind)`

Conversation-shaped evidence is the same source list as [ServerMessage.memories].
Keep those citations on [MemoriesMessageWidget] only.
