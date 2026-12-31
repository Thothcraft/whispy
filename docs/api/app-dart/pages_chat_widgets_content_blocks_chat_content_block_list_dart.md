# `chat_content_block_list.dart`

<small>`pages/chat/widgets/content_blocks/chat_content_block_list.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/content_blocks/chat_content_block_list.dart)</small>

## class `ChatContentBlockList extends StatelessWidget`

Renders the interactable components for a message's `content_blocks`.

Every block the desktop transcript draws as its own control has a component
here, so a turn reads the same on both clients. Thinking, toolCall, citation
and unknown types use their synthesized fallback line only when this list
replaces the body; with a normal body, that text is already covered there.
A text block is rendered here only when the body is the fallback projection:
that keeps prose from disappearing when the same projection also contains
an interactive block, without repeating prose that already has a normal
message body.

### `hasRenderableBlocks(ServerMessage message)`

True when at least one block in [message] has an interactable component.

### `_isRenderable(ChatContentBlock block)`

### `_build(ChatContentBlock block)`

### `build(BuildContext context)`

## class `_StructuredFallbackText extends StatelessWidget`

### `build(BuildContext context)`
