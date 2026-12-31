# `CapturePlayback.swift`

<small>`MainWindow/ChatFirst/CapturePlayback.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/CapturePlayback.swift)</small>

## protocol `CapturePlaybackProviding : Sendable`

Narrow playback boundary owned by the canonical conversation detail. A ready
aggregate artifact is the only state that promises exact moment seeking.

### `resolvePlayback(for capture: ServerConversation)`

## enum `CapturePlaybackResolution : Equatable, Sendable`

## struct `CapturePlaybackFile : Equatable, Sendable`

## struct `CaptureSolePartTiming : Equatable, Sendable`

Where a capture's only audio part sits on the capture's wall clock, taken
from the conversation document exactly the way the server's merge job
stamps a span: the part's first chunk timestamp minus `started_at`. Each
part is silence-filled between chunks, so from that anchor its media time
is wall time. With this, one cached part is as exact as the aggregate.

## struct `CapturePlaybackArtifact : Equatable, Sendable`

### `artifactOffset(forWallOffset wallOffset: TimeInterval)`

Converts the source capture's wall-clock offset into the aggregate
artifact's media offset. It returns nil across a gap or missing span;
callers must not seek a per-file fallback and claim accuracy.

### `wallOffset(forArtifactOffset artifactOffset: TimeInterval)`

Converts the aggregate player's media time back to the source capture's
wall-clock time so the transcript can follow playback without drifting
across gaps between captured audio spans.

## extension `CapturePlaybackResolution`

### `playbackOffset(forWallOffset wallOffset: TimeInterval)`

Media offset for a transcript moment, or nil when this resolution cannot
place the moment exactly. Mirrors `CaptureTranscriptFollowPolicy`, which
already treats a sole-part fallback's media time as capture time.

## enum `CaptureTranscriptFollowPolicy`

## enum `CaptureFocusAcknowledgementPolicy`

## enum `CapturePlaybackScrubPolicy`

Pure geometry for the transport scrubber so a drag maps to media time the
same way in tests and on screen.

## struct `LiveCapturePlaybackProvider : CapturePlaybackProviding`

### `resolvePlayback(for capture: ServerConversation)`

## class `CapturePlaybackController : ObservableObject`

### `clear()`

Selection owns playback identity. Clearing pauses the old capture before
the new detail request begins and invalidates every outstanding resolver.

### `playOrPause()`

### `seekToMoment(wallOffset: TimeInterval)`

Returns true only when the resolution placed the requested wall offset
exactly (aggregate artifact, or a sole-part fallback) and AVFoundation
confirmed the seek completed.

### `setTranscriptOnMediaClock(_ onMediaClock: Bool)`

Swaps the spans a transcript is seeked with, leaving the player where it
is: the media is the same file either way, only the clock its bubbles are
on has changed.

### `playFromMoment(wallOffset: TimeInterval)`

### `seek(toPlaybackOffset offset: TimeInterval)`

### `scrub(toPlaybackOffset offset: TimeInterval)`

Scrub gesture: the thumb follows the pointer immediately; the real seek
happens once when the drag ends so AVFoundation is not flooded.

### `endScrubbing(atPlaybackOffset offset: TimeInterval)`
