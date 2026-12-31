# `MemoryAtlasRenderPlanCache.swift`

<small>`MainWindow/Pages/MemoryGraph/MemoryAtlasRenderPlanCache.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/MemoryAtlasRenderPlanCache.swift)</small>

## class `MemoryAtlasRenderPlanCache`

Reuses the camera-invariant portion of an Atlas render plan during a live
pan or magnification gesture.

`MemoryAtlasRenderPlanner` deliberately keeps a stable entity cohort for a
detail level. Its node and edge selection therefore does not depend on pan
or on the exact zoom within that level, but calculating it still walks the
full graph and allocates priority/fairness buckets. SwiftUI can evaluate the
body many times per second while either gesture is active, so doing that
work per frame becomes visible on production-scale graphs.

The cache is intentionally narrow: it only reuses a plan while
`isCameraMoving` is true and the graph has no active search or timeline
filter. The surface hides SwiftUI labels and hit targets during that state;
Canvas continues to project the cached entity cohort using the current
zoom/pan. When the gesture settles, the planner runs again so collision
admitted labels and interactive targets exactly match the final viewport.
This preserves continuous node fidelity while removing repeated sorting and
cohort-layout work from the gesture hot path.

## class `MemoryAtlasProjection : @unchecked Sendable`

The immutable, expensive part of one Brain Map revision.

A graph response can be large enough that calculating a content digest,
relaxing its layout, sorting its replay connections, and rebuilding the
camera-plan cache is real work. A SwiftUI view initializer is not a safe
owner for any of it: initializers run again whenever unrelated observed
state publishes (for example, a memory sync while the Brain Map is open).

This object is prepared once for a fetched graph revision and then passed
unchanged through every render of that revision. It deliberately owns the
mutable render-plan cache as well, so a gesture retains its cached cohort
instead of recreating it for each frame.
