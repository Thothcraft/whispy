# `conversation_photo_image.dart`

<small>`widgets/conversation_photo_image.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/conversation_photo_image.dart)</small>

## class `ConversationPhotoBytesCache`

Caches a photo's storage request for the lifetime of the owning surface.

Inline photos are decoded without a network request. Terminal misses are
cached too, so an unavailable permanent photo does not retry on every build.

### `load(ConversationPhoto photo, String? conversationId)`

### `_fetchStorageImageSafely(String conversationId, String photoId)`

## class `ConversationPhotoImage extends StatefulWidget`

## class `_ConversationPhotoImageState extends State<ConversationPhotoImage>`

### `initState()`

### `didUpdateWidget(covariant ConversationPhotoImage oldWidget)`

### `build(BuildContext context)`

## Functions

### `_decodeInlinePhoto(String value)`

### `loadConversationPhotoBytes(ConversationPhoto photo, String? conversationId)`
