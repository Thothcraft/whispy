# `LiveTranscriptView.swift`

<small>`MainWindow/Components/LiveTranscriptView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/LiveTranscriptView.swift)</small>

## struct `LiveTranscriptPanel : View`

Self-contained panel that observes LiveTranscriptMonitor internally,
so the parent view does NOT need to observe transcript changes.

## struct `RecordingBarAudioLevels : View`

Self-contained audio level waveforms that observe AudioLevelMonitor internally,
so the parent view does NOT need to observe audio level changes.

## struct `RecordingBarDuration : View`

Self-contained recording duration text that observes RecordingTimer internally.

## struct `RecordingBarTranscriptText : View`

Small view for the recording bar that observes LiveTranscriptMonitor
without forcing the parent to re-render.

## struct `ConversationsLiveTranscript : View`

Live transcript card shown at the top of Conversations while recording —
updates in real time as speech is transcribed. Observes the monitor directly
so the surrounding page doesn't re-render on every segment.

Clicking anywhere on the card invokes `onExpand`, letting the parent present
a full-screen view of the live transcript.

## struct `ConversationsSavingCaptureCard : View`

Replaces the Live card between "capture stopped" and "row in the list".
Same slot, same shape, same last line of transcript — the capture the
user was watching is what is being saved.

## struct `ConversationsLiveTranscriptFullScreen : View`

Full-panel live transcript, presented in place of the Conversations list when
the user expands the compact live card. Observes the monitor directly so it
keeps updating live. Hosted on the same glass panel — paints no ground of its own.

## struct `LiveTranscriptView : View`

Live transcript view showing speaker segments during recording. Each turn renders through the
saved transcript's `SpeakerBubbleView`, so a capture does not change layout or colors once saved.

## Functions

### `body(content: Content)`
