# `conversation_playback_controller.dart`

<small>`utils/audio/conversation_playback_controller.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/audio/conversation_playback_controller.dart)</small>

## class `ConversationPlaybackController extends ChangeNotifier`

Playback state shared by the detail page's audio bar and its transcript.

The page owns and disposes this; the bottom bar attaches its seek handler
and reports player positions, and the transcript reads the highlight and
follow intent. Positions are wall-clock seconds — the same timeline the
transcript segments use — so silence and collapsed gaps behave the same on
both sides.

### `clearPending()`

Consumes the pending point after the bar has applied it.

### `updateSegments(List<TranscriptSegment> segments)`

### `attachSeekHandler(ConversationPlaybackSeekHandler handler)`

### `detachSeekHandler(ConversationPlaybackSeekHandler handler)`

### `suspendFollowing()`

A reader gesture owns the scroll: playback keeps going, following stops.

### `backToCurrent()`

Scroll back to the current line and keep following it.

### `readerMovedTo(TranscriptSegment segment)`

The user dragged or flung the transcript to [segment].

While playing this only suspends following — the audio keeps its place.
Paused or idle it becomes the new read point: the pending wall moves to
the segment's start, the waveform playhead follows, and an already-loaded
player seeks (without starting playback).

### `_clearTargets()`

### `_syncHighlight(String? id)`

### `_recomputeTargets()`

### `dispose()`
