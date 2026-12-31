# `conversation.dart`

<small>`backend/schema/conversation.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/conversation.dart)</small>

## class `TranscriptMatchSnippet`

Grep-style transcript hit from conversation search (seek-to-moment).

## class `SearchMomentSeek`

Seek-to-moment args derived from search hit snippets (find-and-play).

## class `CreateConversationResponse`

## enum `ConversationSource`

## class `ConversationExternalData`

## enum `ConversationVisibility`

### `fromString(String? s)`

## enum `ConversationPostProcessingStatus`

## enum `ConversationPostProcessingModel`

## enum `ConversationStatus`

## class `ConversationPostProcessing`

## enum `ServerProcessingConversationStatus`

### `valuesFromString(String value)`

## class `ConversationPhoto`

## class `CalendarEventLink`

Links a conversation to a Google Calendar event.

## class `AudioFile`

## class `ConversationAudioInfo`

Conversation-level dense playback artifact stamp: one MP3 per conversation
(inter-part gaps collapsed) + the spans manifest for wall-clock mapping.

## class `ServerConversation`

### `keepingTranscriptOf(ServerConversation? loaded)`

List rows omit transcript_segments ("unknown/not loaded, not an empty transcript"), while the
detail page loads the transcript once and reads it back from the provider's list. A refreshed
row with no transcript therefore keeps the one [loaded] already has. A locked row is redacted
on purpose and keeps nothing.

### `toJson()`

### `unassignedSegmentsLength()`

### `speakerWithMostUnassignedSegments()`

### `firstSegmentIndexForSpeaker(int speakerId)`

### `getTag()`

### `getTagTextColor()`

### `getTagColor()`

### `onTagPressed(BuildContext context)`

### `getDurationInSeconds()`

### `_getDurationInSecondsByTranscripts()`

Calculates the conversation duration in seconds based on transcript segments.

Computes the speech span (lastEndTime - firstStartTime) so that speech
recorded late in an ongoing continuous audio stream is not inflated by the
stream's session start offset (#18520).

## class `SyncLocalFilesResponse`

## class `SyncJobStartResponse`

## class `SyncJobStatusResponse`

## enum `SyncedConversationType`

## class `SyncedConversationPointer`

## Functions

### `_transcriptSegmentFromGenerated(wire.GeneratedTranscriptSegment generated)`
