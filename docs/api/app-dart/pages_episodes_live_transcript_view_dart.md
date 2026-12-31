# `live_transcript_view.dart`

<small>`pages/episodes/live_transcript_view.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/live_transcript_view.dart)</small>

## class `LiveTranscriptView extends StatefulWidget`

The live transcript: the capture's recovery and upload banners, then every line as it arrives,
photos in the timeline, speaker naming and Omi's speaker suggestions.

With an [episode] (the episodes overlay is on), it also draws the episode's moment dividers
with their short headings and, under the line they were heard in, the tasks and reminders Omi
captured, each with Undo ([onDismissItem]). Without one it is exactly today's live transcript.

## class `_LiveTranscriptViewState extends State<LiveTranscriptView>`

### `_flatSegmentsFor(CaptureProvider provider)`

### `_coverageFor(CaptureProvider provider)`

### `build(BuildContext context)`

### `_buildPhotoGrid(List<ConversationPhoto> group, List<ConversationPhoto> allPhotos, String? conversationId)`

### `_openPhotoViewer(List<ConversationPhoto> allPhotos, int index, String? conversationId)`

### `_nameSpeaker(String segmentId, int speakerId, CaptureProvider provider)`

### `setState(()`

### `_rejectSuggestion(TranscriptSegment segment, Person person, CaptureProvider provider)`

"Someone Else…" on a suggestion is an answer too: tell Omi this voice is not that person,
then let the user say who it is.

### `_pinnedSuggestion(TranscriptSegment segment, CaptureProvider provider, List<Person> people)`

A pinned near-miss the backend asked about for this unlabeled segment, if its person is known.

### `_acceptSuggestion(TranscriptSegment segment, Person person, CaptureProvider provider)`

"Yes" on the inline suggestion labels every unlabeled line from this speaker.

### `_showsLivePreview(CaptureProvider provider)`

A local-preview session shows the on-device preview instead of the cloud
transcript. Cloud lines can still arrive (phone-mic capture, or audio the
batch journal refused); they keep today's view only when this phone has
no preview engine, and a photo timeline always keeps today's view.

### `_photoChannelActive(BtDevice? connectedDevice)`

Photos reach a live conversation only through camera-capable wearables
(Ray-Ban Meta, OpenGlass). A phone-mic session has no photo channel, so
its empty state must not promise one (#14473).

### `_catchUp(CaptureProvider provider, TranscriptSegment last)`

Where the final transcript ends on the episode page: "Transcribed up to 9:28 AM", then one
tiny line for the audio saved past it. Failures and retries keep the pill, as [_quietBehindLine].

### `_buildUnsyncedWalIndicator(CaptureProvider provider)`

## class `LiveTranscriptDecorations`

Where the episode's moments and captured items sit in the live conversation's transcript.

### `of(Episode? episode, String? conversationId, List<TranscriptSegment> segments)`

## class `_TranscribedUpToRule extends StatelessWidget`

The hairline where the final transcript ends: "Transcribed up to 9:28 AM".

### `build(BuildContext context)`

## class `LivePreviewDivider extends StatelessWidget`

The quiet heading over the on-device preview: "Just now, on this phone".

### `build(BuildContext context)`

## class `LivePreviewTail extends StatefulWidget`

Under the divider: the preview lines the final transcript does not already
cover — the recognizer's still-volatile newest words in lighter text. The
preview carries audio timestamps; only full interval coverage replaces a line.

## class `_LivePreviewTailState extends State<LivePreviewTail>`

### `didChangeDependencies()`

### `_line(LivePreviewLine line, bool first)`

### `build(BuildContext context)`

## class `EpisodeMomentDivider extends StatelessWidget`

"10:51 · Git support idea" between hairlines: where a moment of the episode begins.

### `build(BuildContext context)`

## class `EpisodeCapturedItemCard extends StatelessWidget`

A task or reminder Omi heard, under the line it was heard in. Provisional items carry Undo;
once the conversation's processing saved it, it says so.

### `build(BuildContext context)`
