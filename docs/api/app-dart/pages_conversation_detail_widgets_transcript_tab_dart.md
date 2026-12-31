# `transcript_tab.dart`

<small>`pages/conversation_detail/widgets/transcript_tab.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/transcript_tab.dart)</small>

## class `TranscriptWidgets extends StatefulWidget`

The conversation detail's Transcript tab: the speaker-summary action, then the transcript (or
the imported text of an external conversation), with segment editing and speaker naming.

## class `_TranscriptWidgetsState extends State<TranscriptWidgets> with AutomaticKeepAliveClientMixin`

### `dispose()`

### `_beginSelection(ConversationDetailProvider provider)`

### `_toggleSelection(TranscriptSegment segment)`

### `setState(()`

### `_assignSelection(ConversationDetailProvider provider)`

### `_finishLabeling(ConversationDetailProvider provider)`

Done: one summary update for the whole pass, then the outcome of the last tag.

### `_undoLabel(ConversationDetailProvider provider)`

### `_dismissSearchIfEmpty()`

### `_requireConnection()`

### `_editSegmentText(ConversationDetailProvider provider, int segmentIndex)`

### `_nameSpeaker(ConversationDetailProvider provider, String segmentId, int speakerId)`

### `_confirmSpeakerLabel(ConversationDetailProvider provider, TranscriptSegment segment)`

"Yes" under a line Omi named by voice: the user's answer for every line from that voice.

### `_rejectSpeakerLabel(ConversationDetailProvider provider, TranscriptSegment segment)`

"Not <name>": clears that label from the voice and tells Omi not to match it that way again.

### `_reviewEarlierMatches(SpeakerTagOutcome outcome)`

### `build(BuildContext context)`

### `_buildTranscript(ConversationPlaybackController? controller, Widget? tail)`

## class `_TranscriptHeading extends StatelessWidget`

"Transcript · 2 speakers" over the lines (Omi v8 transcript heading): how many voices took part,
counting the owner once. The length is in the header's date chip, so it is not repeated here.

### `_hasUnnamedVoice(ServerConversation conversation, List<Person> people)`

### `build(BuildContext context)`

## class `_PlaybackFollowScope extends StatefulWidget`

Rebuilds the transcript when playback follow changes, and not when a reader
scroll only moves the highlighted line. That highlight is [ConversationPlaybackController.highlightedSegment].

## class `_PlaybackFollowScopeState extends State<_PlaybackFollowScope>`

### `initState()`

### `didUpdateWidget(_PlaybackFollowScope oldWidget)`

### `dispose()`

### `_capture()`

### `_onController()`
