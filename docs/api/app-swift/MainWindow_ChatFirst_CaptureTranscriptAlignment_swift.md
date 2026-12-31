# `CaptureTranscriptAlignment.swift`

<small>`MainWindow/ChatFirst/CaptureTranscriptAlignment.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/CaptureTranscriptAlignment.swift)</small>

## struct `RecognizedWord : Equatable, Sendable`

One recognized word on the audio's own clock (seconds into the media).

## struct `CaptureTranscriptMatch : Equatable, Sendable`

A transcript segment that was located in the audio: where the transcript
says it is versus where the words were actually heard.

## struct `CaptureTranscriptOffsetCurve : Equatable, Sendable`

A piecewise-linear "transcript time → audio time" correction anchored on
matched segments. Between anchors the shift interpolates; outside them it
holds the nearest anchor's shift, so a capture whose delivery gaps sit in
the middle is corrected on both sides of the gap.

### `offset(at transcriptTime: TimeInterval)`

## struct `Anchor : Equatable, Sendable`

## struct `CaptureTranscriptSyncReport : Equatable, Sendable`

What a resync did, for the status line and the log.

## enum `CaptureTranscriptAlignmentPolicy`

Word-level alignment of a capture's transcript against speech recognized
from its stored audio. The transcript keeps every speaker, name, and edit;
only `start`/`end` move onto the audio's clock.

Why this exists: the backend stamps segment times on the speech provider's
stream clock, which falls behind wall time whenever device audio drops out,
while the stored audio keeps real receive times. The two drift apart over a
session, so no fixed formula can line them up; listening to the audio can.
