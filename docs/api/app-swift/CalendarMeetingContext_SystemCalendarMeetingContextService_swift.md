# `SystemCalendarMeetingContextService.swift`

<small>`CalendarMeetingContext/SystemCalendarMeetingContextService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/CalendarMeetingContext/SystemCalendarMeetingContextService.swift)</small>

## enum `SystemCalendarAuthorizationState : Sendable`

## struct `DesktopMeetingParticipant : Equatable, Sendable`

## struct `SystemCalendarEventSnapshot : Equatable, Sendable`

## enum `DesktopMeetingSource : Equatable, Sendable`

## struct `DesktopMeetingPayload : Equatable, Sendable`

## protocol `SystemCalendarEventProviding : Sendable`

### `authorizationState()`

### `requestAccess()`

### `events(in interval: DateInterval)`

## protocol `DesktopMeetingUploading : Sendable`

### `upload(_ payload: DesktopMeetingPayload)`

## extension `DesktopMeetingUploading`

### `upload(_ payload: DesktopMeetingPayload, authorizationSnapshot: RuntimeOwnerAuthorizationSnapshot?)`

## actor `EventKitSystemCalendarProvider : SystemCalendarEventProviding`

### `authorizationState()`

### `requestAccess()`

### `events(in interval: DateInterval)`

## struct `BackendDesktopMeetingUploader : DesktopMeetingUploading`

### `upload(_ payload: DesktopMeetingPayload)`

## actor `SystemCalendarMeetingContextService`

### `prepareAroundNow(now: Date = Date())`

Called asynchronously when a meeting is detected. This recording-context path can prompt;
the meeting-brief setting also has an explicit user-initiated request path.
A denied/restricted decision is terminal until macOS reports a different authorization state.

### `syncAuthorizedEvents(overlapping recordingInterval: DateInterval)`

Finalization never prompts. It only consumes an existing grant, and every error is fail-open
so calendar work cannot prevent the recording from becoming a conversation.

### `activeEventIDs(now: Date = Date(), covering previousCaptureEnd: Date? = nil)`

Local continuity evidence only: never prompts or uploads. Short caching keeps the
one-second audio probe from repeatedly querying EventKit; end times are checked every call.

### `requestBriefAccess()`

A deliberate settings gesture may request Calendar access for the local meeting-brief pilot.
Reading upcoming events never uploads them or triggers the recording-context sync path.

### `upcomingAuthorizedEvents(now: Date, horizon: TimeInterval)`
