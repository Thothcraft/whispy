# `conversation_bottom_bar.dart`

<small>`widgets/conversation_bottom_bar.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/conversation_bottom_bar.dart)</small>

## enum `ConversationBottomBarMode`

## enum `ConversationTab`

The conversation page's tabs, in no particular order (the page owns the order).

## class `ConversationBottomBar extends StatefulWidget`

## enum `_AudioFailure`

Why the detail player cannot play, shown as a persistent inline label with
a Try Again pill. Bounded reasons for analytics — never raw URLs or errors.

## class `_UrlsRequestFailed implements Exception`

A failed /urls request carrying the classified [ApiProblem] so the bar can
tell "no audio" apart from "the request never returned".

## class `_ConversationBottomBarState extends State<ConversationBottomBar>`

### `_getSortedAudioFiles()`

### `initState()`

### `didUpdateWidget(ConversationBottomBar oldWidget)`

### `_audioSourceFingerprint()`

### `_invalidateAudioSource()`

### `_refreshWaveformMetadata()`

### `dispose()`

### `_calculateTotalDuration()`

The length shown before playback starts, from the conversation alone. Replaced by the plan's
length once the URLs resolve.

### `_getCombinedPosition(int? currentIndex, Duration trackPosition)`

### `seekToTranscriptSegment(double segmentStartSeconds, double segmentEndSeconds)`

Seek to a transcript segment and play from there (unbounded).

Uses strict wall→playback mapping (no gap-snap) so a segment whose start
falls in a collapsed inter-part gap does not jump into a later span
(#4471). Works on the dense conversation artifact and on a part playlist
whose parts carry their start times; otherwise playback is unavailable.

### `_initAudioIfNeeded()`

Resolves the conversation's audio and loads it into a new player. True when it can play; on
any failure says so inline, leaves no player behind and lets the next tap try again.

### `setState(()`

### `_pollPlaybackUrls(ServerConversation conversation, int generation)`

Polls for playable URLs inside the shared 90 s budget; each fetch and
delay is bounded by the time left and raced against teardown so disposal
and deadlines always win. Returns the response, or null when the budget
ran out, the load was superseded, or a request failed.

### `request()`

### `_loadPlayback(ServerConversation conversation, int generation)`

### `_attachPlayerListeners(AudioPlayer player)`

One central subscription set feeding the waveform, remaining time and
the shared controller — no nested stream ownership in build.

### `_updateMissingRanges(AudioUrlsResponse urls, ServerConversation conversation)`

The wall ranges the waveform dims: parts that cannot play yet (pending,
unavailable) placed by their timestamps, plus the mapper's collapsed
gaps. A part with no timestamp is unplaceable — reported separately,
never given an invented range.

### `_retryAudio()`

Try Again after an inline failure: drop the failed player and re-run the
whole resolve so init is never stuck "forever initialized".

### `_togglePlayPause()`

### `_partialAudioLabel(AppLocalizations l10n)`

"0:03 of 5:49 audio saved" when the stored audio covers much less than
the conversation: a short player is a short file, not a broken one
(#19243). Shown until playback moves; the remaining time takes the slot
after that and whenever the audio covers the conversation.

### `_formatDurationRemaining(Duration position)`

### `build(BuildContext context)`

### `_buildBottomBar(BuildContext context)`

### `_buildRecordingBar()`

### `_buildDetailBar(BuildContext context)`

The detail page's one bar (v3): on Transcript the recording's waveform player with a round Ask
button beside it; on Summary, or a conversation without audio, the Ask Omi bar alone. The
summarizing app is picked from the ⋯ menu. A conversation still in progress that this phone is
capturing has End Conversation beside Ask Omi, the pendant double-tap's action.

### `_askOmi()`

### `_buildAskBar(BuildContext context)`

"Ask Omi", centred in a full-width 56 pt capsule.

### `_buildAskButton(BuildContext context)`

The round Ask button beside the player: a 56 pt circle in the primary ink, as tall as the bar.

### `_buildPlayer()`

Play/pause, the recording's waveform (tap or drag to seek) and the time left.
Pills float above the bar: Back to Current while the reader owns the
scroll, Try Again after an inline failure.

### `_buildPlayPauseButton()`

Play/pause: a 40 pt circle in the primary ink, labelled for screen readers.

### `_buildWaveform()`

The waveform runs on the transcript's wall clock: speech bars from
segment times, the playhead from the mapped wall position, and missing
parts dimmed in place. The remaining-time label stays on heard audio.

### `onSeekFraction(double fraction)`

### `_seekToCombinedPosition(Duration targetPosition)`

### `_buildStopButton()`

## class `ConversationPlaybackPlan`

How the detail player plays a conversation, decided from the playback URLs: the dense
conversation MP3 when it is ready, else a playlist of the parts that are, else nothing (with
[failure] saying why). Parts that cannot play are left out of the playlist, its offsets and its
length, so the time left and seeking match what is heard.

## class `_WaveformPainter extends CustomPainter`

The player's waveform: one rounded bar per speech level, played bars in [played] up to
[progress] and the rest in [unplayed]. Silent slices keep a short bar so the track stays
visible. Bars inside a [dimRanges] wall fraction — a part that cannot play or a collapsed
gap — render in [dimmed] regardless of progress so missing audio reads as missing.

### `_isDimmed(double fraction)`

### `paint(Canvas canvas, Size size)`
