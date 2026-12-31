# `FloatingBarSurfaceFloor.swift`

<small>`FloatingControlBar/FloatingBarSurfaceFloor.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarSurfaceFloor.swift)</small>

## enum `FloatingBarSurfaceFloor`

The window-frame floor implied by the floating bar's live presentation.

Every scrunched-notch report has had one shape: a resize path derived the
closed surface from what *it* believed was showing — the bare idle lobe,
the listening island — instead of from the state that was actually
mounted, and the window settled on that stale size with a card, a status
banner, or the thinking mark still rendering inside it. #12630 and #12882
fixed the call sites they could see by routing them through the composed
sizing authorities. That leaves every future call site, every ordering
race between two resizes aimed at the same transition, and AppKit auto
layout free to reintroduce the class.

This policy closes the class at the one boundary every path crosses. The
closed surface is a pure function of presentation state; whatever resized
the window, once the frame settles it may never be smaller than that
surface. The window computes the floor from its sizing authorities and
asks this policy whether the frame (or the frame an in-flight animation is
heading for) needs correcting. Pure so it is testable without a display.

## enum `Deferral : Equatable`

Why the floor is not enforced at this moment. Each case is a surface
that legitimately owns the frame for its duration.
