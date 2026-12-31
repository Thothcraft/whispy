# `ScreenTaskAuthority.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskAuthority.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskAuthority.swift)</small>

## struct `ScreenTaskFrameBinding : Sendable`

Immutable capture authority survives suppressed distribution, departure and rollback queues.

### `isCurrent()`

## enum `ScreenTaskPrivacy`

## struct `ScreenTaskCaptureResolution`

Resolve fallback identity before capture, never label new pixels with the vanished window's authority.

## class `ScreenTaskAdmissionAuthority : @unchecked Sendable`

Admission expires even when a flag reload never completes. Uptime is monotonic.

### `refresh(enabled: Bool, requestedAt: TimeInterval? = nil, authorization: RuntimeOwnerAuthorizationSnapshot? = nil)`

### `disable()`

### `snapshot()`

### `isCurrent(_ token: UInt64)`

## struct `ScreenTaskLease : Sendable`

### `isCurrent()`

## enum `ScreenTaskWorkAuthority`

Shared transport checks this at the actual dispatch, including auth retries.
Ordinary legacy work retains frame privacy/owner authority but does not need a feature lease.

## enum `ScreenTaskAuthorizedOperation`

Never let an awaited helper's return value cross an original-owner mutation boundary.
