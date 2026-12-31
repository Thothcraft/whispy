# `conversation_source_for_device.dart`

<small>`services/capture/conversation_source_for_device.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/conversation_source_for_device.dart)</small>

## Functions

### `conversationSourceForDeviceType(DeviceType? type)`

Maps a connected capture device to the `source` string the app sends on the
`/v4/listen` websocket (`?source=...`).

This value is the sole signal the backend uses to label a conversation's
provenance (`ConversationSource`). Getting it wrong is silent: audio still
streams and transcribes, but the conversation is mislabeled — e.g. Ray-Ban
Meta glasses would not be recognized as their own source, and the photo
pipeline's source-aware relabel (`resolve_photo_conversation_source`) would
not preserve `rayban_meta`.

Kept as a pure, exhaustive switch so a newly added [DeviceType] fails the
compile here (no `default`) and is caught by the unit test, rather than
silently streaming with a null/wrong source.
