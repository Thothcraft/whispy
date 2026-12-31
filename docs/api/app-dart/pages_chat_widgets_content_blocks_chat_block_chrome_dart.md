# `chat_block_chrome.dart`

<small>`pages/chat/widgets/content_blocks/chat_block_chrome.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/content_blocks/chat_block_chrome.dart)</small>

## class `ChatBlockCard extends StatelessWidget`

Shared visual chrome for chat content-block components.

Deliberately uses compact link-card paddings, radius, and colors so
structured blocks read as one family inside the transcript.

### `build(BuildContext context)`

## class `ChatBlockEyebrow extends StatelessWidget`

Small caption row naming the block's entity ("Task", "Goal", ...).

### `build(BuildContext context)`

## class `ChatBlockUnavailable extends StatelessWidget`

Terminal state for a block whose entity cannot be resolved any more.

### `build(BuildContext context)`

## class `ChatBlockLoading extends StatelessWidget`

Placeholder while the owning store is still hydrating the entity.

### `build(BuildContext context)`

## class `ChatBlockLinkCard extends StatelessWidget`

Summary + single destination action, shared by the goal/capture/conversation
memory link blocks.

### `build(BuildContext context)`
