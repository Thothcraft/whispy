# `SpatialOverlayResolver.swift`

<small>`SpatialOverlay/SpatialOverlayResolver.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/SpatialOverlay/SpatialOverlayResolver.swift)</small>

## struct `SpatialOverlayDesktopSnapshot : Equatable`

## struct `SpatialOverlayAnchorSpec : Equatable`

## struct `SpatialOverlayAnchorResolution : Equatable`

## enum `SpatialOverlayResolutionFailure : Error, Equatable, CustomStringConvertible`

## protocol `SpatialOverlayTargetProvider`

### `candidates(in snapshot: SpatialOverlayDesktopSnapshot, for spec: SpatialOverlayAnchorSpec)`

## struct `SpatialOverlayStaticTargetProvider : SpatialOverlayTargetProvider`

### `candidates(in snapshot: SpatialOverlayDesktopSnapshot, for spec: SpatialOverlayAnchorSpec)`

## struct `SpatialOverlayAnchorResolver`

## struct `SpatialOverlayReplayFixture : Equatable`

### `place(_ anchorSpec: SpatialOverlayAnchorSpec)`
