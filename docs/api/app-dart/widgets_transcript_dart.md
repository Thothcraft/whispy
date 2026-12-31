# `transcript.dart`

<small>`widgets/transcript.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/transcript.dart)</small>

## class `TranscriptWidget extends StatefulWidget`

## class `TranscriptScrollState`

## class `TranscriptScrollStateStore`

Owns live-transcript scroll intent for one mounted page.

A new page gets a fresh store and therefore starts at the live edge. The
same page can still reuse its position when its transcript switches between
the text-only and photo timeline layouts.

### `forSession(String sessionId)`

## class `_TranscriptWidgetState extends State<TranscriptWidget>`

### `_getSpeakerBubbleColor(bool isUser, int speakerId, Person? person)`

### `_getSpeakerAvatarColor(bool isUser, int speakerId, Person? person)`

### `_getSpeakerAvatar(int speakerId, bool isUser, Person? person)`

### `initState()`

### `_syncSegmentKeys()`

### `_rebuildMatchKeys()`

### `didUpdateWidget(TranscriptWidget oldWidget)`

### `dispose()`

### `_onScroll()`

### `_interruptAutoScroll()`

Cancels any in-flight follow on behalf of a reader gesture.

Setting the flags alone is not enough: the running `animateTo` keeps
driving the Scrollable and can yank the reader back to the live edge.
Stopping at the current offset kills the driven activity immediately, and
clearing [_activeFollow] lets a later follow (e.g. the jump button) start
fresh instead of awaiting this cancelled one.

### `_onReaderPointerDown(PointerDownEvent event)`

### `_onReaderPointerMove(PointerMoveEvent event)`

### `_driveReaderDrag(double dy)`

### `_endReaderDrag(int pointer)`

### `_restoreAnchor()`

### `_setIsAtBottom(bool value)`

### `didChangeDependencies()`

### `_scrollToSearchResult()`

### `_scrollToContext(BuildContext context)`

### `_scrollToSearchResultFallback()`

### `_getDecodedText(String text)`

### `_highlightSearchMatchesWithKeys(String text, String searchQuery, int segmentIndex)`

### `build(BuildContext context)`

### `buildRow(BuildContext context, int idx)`

### `_findChildIndex(Key key)`

### `_speakerTarget(TranscriptSegment data, Widget child)`

The avatar (and name) of a speaker other than Omi opens the sheet that names them.

### `open()`

### `_buildSegmentItem(int segmentIdx, List<Person> people, SpeakerNames names, Set<String> askSegmentIds)`

### `_buildDetailLine(int segmentIdx, List<Person> people, SpeakerNames names, Set<String> askSegmentIds)`

One line of a saved conversation (Omi v8 `.tt`): who spoke and when, then what they said, with
no bubble or avatar. The name and time are 13/600 in the tertiary ink (the owner's in the
primary ink, a voice nobody has named underlined with dots); the words are 17 pt at a 1.5 line
in 80 % ink (the owner's in the primary ink). Tapping the name names the speaker; tapping the
line plays the recording from there; double-tapping the words edits them.

### `play()`

### `_buildSegmentFooter(TranscriptSegment data, bool isUser)`

### `_buildTranslationNotice()`

## class `LiteTranscriptWidget extends StatelessWidget`

### `_processText(List<TranscriptSegment> segments)`

### `build(BuildContext context)`

## Functions

### `tryDecodingText(String text)`
