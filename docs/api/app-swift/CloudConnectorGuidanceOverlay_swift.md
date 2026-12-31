# `CloudConnectorGuidanceOverlay.swift`

<small>`CloudConnectorGuidanceOverlay.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/CloudConnectorGuidanceOverlay.swift)</small>

## struct `CloudConnectorCopyField : Identifiable, Sendable`

One copy row on the assisted cloud-connector card. `id` must be unique across
the card — never derive it from `label` alone (duplicate labels crash SwiftUI).

## struct `CloudConnectorCopySection : Identifiable, Sendable`

A visible group of copy rows on the assisted cloud-connector card.

## class `CloudConnectorGuidanceOverlay`

### `presentClaudeAddHint(windowFrame: CGRect, candidates: [SpatialOverlayAnchorCandidate])`

### `presentClaudeConnectHint(windowFrame: CGRect, candidates: [SpatialOverlayAnchorCandidate])`

### `presentInstructionCard(title: String, subtitle: String, near anchor: CGRect?)`

Non-pointing instruction card, shown when we cannot anchor to a real target (e.g.
the Screen Recording permission fallback). It explains what to do and is placed
near the relevant window (System Settings) so the user connects the dots.

### `repositionDragCard(near anchor: CGRect)`

### `dismiss()`

### `automationState()`

### `presentAutomationFixture(_ fixture: SpatialOverlayDogfoodFixture)`

## enum `PermissionDragDirection : String, Equatable`

## class `ScreenRecordingDragTargetState : ObservableObject`

## class `AppBundleDragSourceNSView : NSView, NSDraggingSource`

Uses the same file-URL pasteboard payload as dragging an app from Finder.

### `draggingSession(_ session: NSDraggingSession, movedTo screenPoint: NSPoint)`

## Functions

### `makeNSView(context: Context)`

### `updateNSView(_ view: AppBundleDragSourceNSView, context: Context)`

### `path(in rect: CGRect)`
