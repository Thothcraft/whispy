# `OnDeviceMeetingIdentityService.swift`

<small>`CalendarMeetingContext/OnDeviceMeetingIdentityService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/CalendarMeetingContext/OnDeviceMeetingIdentityService.swift)</small>

## struct `MeetingScreenActivitySnapshot : Equatable, Sendable`

## protocol `MeetingScreenActivityProviding : Sendable`

### `snapshots(overlapping interval: DateInterval)`

## actor `RewindMeetingScreenActivityProvider : MeetingScreenActivityProviding`

### `snapshots(overlapping interval: DateInterval)`

## enum `OnDeviceMeetingIdentityExtractor`

## extension `MeetingScreenActivitySnapshot`

## actor `OnDeviceMeetingIdentityService`

### `syncIdentity(overlapping interval: DateInterval)`

## struct `OwnerIdentity : Sendable`

The signed-in user's own names and emails, so their tile is never listed as someone else.

## extension `String`
