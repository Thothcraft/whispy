# `ScreenCaptureService.swift`

<small>`ScreenCaptureService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ScreenCaptureService.swift)</small>

## class `ScreenCaptureService : Sendable`

### `captureActiveWindowAsync()`

Async capture - main entry point.

On macOS 14+ this still runs the ONE-SHOT ScreenCaptureKit path — a fresh
`SCContentFilter` and a fresh capture session, i.e. a fresh TCC authorization —
and it deliberately has no remaining macOS 14 caller: the only live call site is
the macOS 13.x fallback branch of the capture tick, which routes to the
screencapture CLI instead. Do NOT reach for this from a timer or a loop on
macOS 14+; that is exactly the per-frame authorization sampling that made the
consent dialog re-fire (see docs/screencapture-consent-reprompt.md). Use
`captureWindowCGImage`, which preserves the `.permissionDeclined` classification
this `Data?` return erases.

### `captureWindowCGImage(windowID: CGWindowID, maxSize: CGFloat = ScreenCaptureService.maxSize)`

Capture a specific window by ID (avoids re-resolving the active window).
Returns a detailed result so the caller can distinguish transient window
disappearance from real capture failures.

### `captureActiveWindowCGImage()`

Resolve and capture the active window while retaining whether the target
disappeared/unavailable versus the capture engine failing.

### `encodeJPEG(from cgImage: CGImage)`

Encode a CGImage to JPEG data. Public wrapper for use by callers that need JPEG once.
Wrapped in autoreleasepool because callers often run this in detached Tasks
on the cooperative thread pool, which doesn't drain autorelease pools.

### `captureActiveWindow()`

Capture the active window and return as JPEG data (synchronous - legacy)

## enum `ScreenRecordingRequestDestination : Equatable`

## enum `WindowCaptureResult`

Result of an attempted per-window capture.
Distinguishes "the window went away" (normal — the user closed a tab / modal)
from a real capture engine failure (permission revoked, stream error, etc.).

## enum `CaptureErrorClass : Equatable`

Coarse classification of a thrown ScreenCaptureKit capture error.
