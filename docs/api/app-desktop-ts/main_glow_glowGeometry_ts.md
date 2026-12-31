# `glowGeometry.ts`

<small>`main/glow/glowGeometry.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/glow/glowGeometry.ts)</small>

## type `Rect =`

## type `DisplayLike =`

The subset of Electron's Display we need — keeps this module Electron-free.

## type `GlowTargetInput =`

## type `GlowPlan =`

## type `GlowDecision =`

## Functions

### `overlaps(a: Rect, b: Rect)`

### `withinSomeWorkArea(rect: Rect, displays: DisplayLike[])`

Is the rect inside some display's work area (allowing edge slop)?
