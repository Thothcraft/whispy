# `RewindCaptureExclusion.swift`

<small>`Rewind/Core/RewindCaptureExclusion.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindCaptureExclusion.swift)</small>

## struct `RewindCaptureOwnerSnapshot : Equatable, Sendable`

### `isCurrent()`

## enum `RewindCaptureOwnerGeneration`

A synchronous session fence for local-only/anonymous capture, where an
authenticated authorization snapshot may not exist. It also closes the
same-uid sign-out/sign-in window by refusing admission during retargeting.

## struct `RewindCaptureExclusionSnapshot : Equatable, Sendable`

Owner/app admission token carried by a frame from capture into Rewind storage.
The generation changes synchronously when an app is excluded or re-included,
so an already queued frame cannot cross the persistence boundary afterward.

## struct `RewindCaptureExcludedError : Error, Sendable`

## enum `RewindCaptureExclusionGeneration`

Synchronous exclusion fence shared by the MainActor settings UI and the
RewindIndexer actor. Leases cover only encoder/DB critical sections (not OCR)
so changing privacy settings never waits on model/OCR work.

## enum `RewindExcludedVideoChunkCleanupJournal`

Retry journal for a stale frame whose video writer has already finalized by
the time exclusion rejects its database insert. The existing encoder
abandonment marker only covers an active writer; this small owner-scoped
journal keeps a finalized path retryable if deleting it fails transiently.
