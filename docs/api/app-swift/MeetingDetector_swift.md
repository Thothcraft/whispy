# `MeetingDetector.swift`

<small>`MeetingDetector.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MeetingDetector.swift)</small>

## class `MeetingDetector`

### `start()`

Begin observing app changes and polling. The first off-main probe asynchronously
establishes readiness and provisional capture state.

### `stop()`

Stop all observation. Resets pending-off state; `isMeetingActive` is left as-is.

### `applySnapshot(_ snapshot: CallAudioSnapshot, calendarEventIDs: Set<String> = [])`

Apply one probe. Updates the mic-session ledger and the poll cadence, then the meeting
state. Exposed for tests; the timer and workspace notifications drive it via `tick()`.

### `applyDetected(_ detected: Bool, callIDs: Set<String> = [], calendarEventIDs: Set<String> = [])`

Apply a boolean detection result, honoring the off-hysteresis. Exposed for tests; normally
driven by the poll timer and workspace notifications via `tick()`.

### `requestNoteTakingNotice()`

Called only after a successful rotation. A late commit can owe a notice during
a resume hold, but retired meetings cannot arm one and inactive capture cannot show it.

### `clearPendingCallChange()`

### `restorePendingCallChange()`

### `triggerProbeForTesting()`

## struct `MeetingCallIdentityTracker`

Tells one call from the next while the detector stays "in a meeting".

Leaving one Google Meet and joining another within the off grace period (the next Meet's
green room takes the microphone within seconds) never produces an off edge, so both calls
used to land in one conversation. Identities from one `CallAudioSnapshot` separate them:
`meet:<code>` for a Google Meet window, `app:<bundle>` for a native call app, and
`app:<bundle>#<n>` when `CallAppReleasePolicy` says a mic release ends that app's call.
A call counts as new when an identity not seen earlier in this meeting stays
visible for `confirmationPeriod` **and replaces** the call in progress: that call's
identities are gone, or the microphone dropped shortly before the new identity appeared
(leaving A with its tab still open). A new identity merely appearing alongside the current
call (the next meeting's green room opened early, a huddle started mid-Meet) does not rotate.
Identities seen before never count again within the meeting, so switching tabs away from a
Meet and back does not rotate. No identities at all (no Screen Recording permission, a web
call that is not Meet) degrades to the old behaviour: one conversation until the off edge.
