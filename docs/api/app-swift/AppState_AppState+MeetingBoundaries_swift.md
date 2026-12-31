# `AppState+MeetingBoundaries.swift`

<small>`AppState/AppState+MeetingBoundaries.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/AppState+MeetingBoundaries.swift)</small>

## extension `AppState`

### `automationObserveMeetingBoundary(active: Bool)`

### `meetingRelaunchRole(mode: AssistantSettings.AudioRecordingMode)`

Calendar evidence is local and authorized; the strict on-edge audio rule still applies.
This runs before any STT session or websocket is created, so both paths start as meeting.

### `ensureMeetingDetector(for mode: AssistantSettings.AudioRecordingMode)`

Keeps the probe's evidence policy aligned with settings changes during a recording.
Replacing the detector drops its call identities and any pending call change; the new
detector adopts whatever call is on as the current one.

### `handleMeetingObservation(active: Bool, endedAt: Date? = nil)`

Serializes detector edges with session rotation. A second edge that lands
while local STT tails are flushing replaces the pending level; after the
current rotation completes we converge to the newest observed state.
