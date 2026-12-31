# `audio.dart`

<small>`backend/http/api/audio.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/audio.dart)</small>

## class `AudioFileUrlInfo`

Audio file info from signed URL endpoint

## class `ConversationAudioUrlInfo`

Conversation-level dense playback artifact from the /urls endpoint: one MP3
with inter-part gaps collapsed, plus the spans manifest for wall-clock
mapping (segment seek, scrubber gap shading).

## class `AudioUrlsResponse`

Response of the /urls endpoint. While any file is pending the backend is
building its playback artifact; poll again after [pollAfterMs].

## Functions

### `getAudioHeaders()`

### `precacheConversationAudio(String conversationId)`

Pre-cache audio files for a conversation.
