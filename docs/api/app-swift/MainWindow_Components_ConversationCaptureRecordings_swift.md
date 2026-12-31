# `ConversationCaptureRecordings.swift`

<small>`MainWindow/Components/ConversationCaptureRecordings.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ConversationCaptureRecordings.swift)</small>

## extension `ConversationSource`

## struct `CaptureGroupRecording : Identifiable, Equatable`

One device's recording of the event the open conversation belongs to.

## extension `CaptureGroupPresentation`

## extension `Notification .Name`

## class `CaptureGroupSeparationController : ObservableObject`

### `separate(recordingID: String, reload: () async -> Void)`

### `reset()`

## enum `Phase : Equatable`

## struct `CaptureRecordingsAnchorKey : PreferenceKey`

Where the device stack sits, so the recordings panel can hang from it without the header
having to make room for it.

## struct `CaptureRecordingsStackButton : View`

The end of the header's metadata line for an event more than one device recorded: the
devices as a small overlapping stack plus a count. It opens `CaptureRecordingsPanel`.

## struct `CaptureRecordingsPanel : View`

Each recording of the event: device, time range, the one on screen checked. A row opens its
recording; Separate… splits it out behind the host's confirmation.

## struct `CaptureRecordingsPanelHost : ViewModifier`

Hangs `CaptureRecordingsPanel` from the header's device stack and owns the separation
confirmation, so the page composes one modifier instead of three pieces of state.

### `body(content: Content)`

## extension `CaptureGroupSeparationController .Phase`
