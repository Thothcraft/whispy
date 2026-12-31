# `ProactiveAssistantOrchestrationPolicy.swift`

<small>`ProactiveAssistants/Core/ProactiveAssistantOrchestrationPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/ProactiveAssistantOrchestrationPolicy.swift)</small>

## enum `ScreenCaptureHealth : String, Equatable`

## struct `ScreenCaptureFailureTracker`

## enum `ProactiveAssistantOrchestrationPolicy`

## enum `ScreenshotAppDecision : Equatable`

## enum `VideoCallThrottleDecision : Equatable`

## enum `DistributionDecision : Equatable`

## struct `ProactiveScreenshotCaptureGate`

## struct `ProactiveVideoCallThrottleGate`

## struct `ProactiveFrameDistributionGate`

## enum `Action : Equatable`

## struct `ProactiveCaptureTrigger`

Gating policy for the screen-capture loop. The goal is to avoid taking a
full screenshot on a fixed cadence when nothing has changed. Instead, the
loop polls cheap signals (idle time, active app/window) at a fast rate and
only proceeds to a full capture when the user context changes or a heartbeat
interval elapses. For heartbeat ticks it captures a tiny preview and computes
a similarity index against recent previews, so static or cycling screens are
skipped without a full screenshot.

### `previewSimilarity(to hash: UInt64)`

Similarity index between a preview hash and the recent preview history.
Returns 1.0 for an exact match and 0.0 for a completely different 64-bit
hash. The index uses Hamming distance over the dHash output.

### `shouldSkipPreview(_ hash: UInt64, similarityThreshold: Double)`

Returns true when the preview is similar enough to a recent preview that
the full capture can be skipped.

## enum `Decision : Equatable`

## enum `PreviewSimilarityThresholdPolicy`

Per-app preview-similarity thresholds for heartbeat dedupe.
Similarity ≥ threshold → skip full capture.
Higher = only near-identical frames skip (catch small edits).
Lower = tolerate noisy pixel churn (games/media/social).

Tiers (chosen for 80px dHash noise):
- 0.99 notes/docs:  1/64 bit flip (≈0.984) must still capture text edits
- 0.96 code/IDE:    text dense but gutter/minimap/status tick often
- 0.95 default:     generic desktop apps
- 0.92 chat:        avatars/typing/unread badges pulse
- 0.90 browser:     tab strip/favicon/network chrome noise; site title can raise/lower
- 0.88 media player: artwork/progress bar animates
- 0.85 social web:  feeds/autoplay thumbs thrash
- 0.82 games:       near-constant pixel motion; keep sparse keyframes only
