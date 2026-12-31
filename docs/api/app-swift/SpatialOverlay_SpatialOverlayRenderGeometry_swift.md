# `SpatialOverlayRenderGeometry.swift`

<small>`SpatialOverlay/SpatialOverlayRenderGeometry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/SpatialOverlay/SpatialOverlayRenderGeometry.swift)</small>

## struct `SpatialOverlayRenderGeometry : Equatable`

Pure, testable description of how the guidance overlay is laid out **inside its
panel** — the bubble rect, the pointer (arrow) rect, and the rendered arrow apex.

This is the single source of truth shared by the SwiftUI view that draws the
overlay (`CloudConnectorGuidanceView`) and the dogfood tests. The whole point is
that the pixel the user sees (`globalRenderedArrowTip`) is provably the same point
the solver intended (`SpatialOverlayPlacementResult.globalArrowTip`). Before this
module the apex math lived only inside the private SwiftUI view and was never
asserted, so the rendered arrow could drift from the solver target with no test
catching it.

Coordinate spaces:
- The solver works in **AppKit global** coordinates (origin bottom-left of the
primary display, +y up). `placement.arrowTipInPanel` is panel-local AppKit
(origin bottom-left of the panel, +y up).
- SwiftUI draws top-left origin, +y down. `pointerFrame`/`bubbleFrame`/
`renderedArrowTip` are in that SwiftUI panel-local space so the view can consume
them directly.
