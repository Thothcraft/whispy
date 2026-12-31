# `RewindSurfaceLayout.swift`

<small>`Rewind/UI/RewindSurfaceLayout.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/RewindSurfaceLayout.swift)</small>

## enum `RewindSurfaceLayout`

Where Rewind's two objects sit and how wide they are. Every value is delegated.

## enum `RewindStageFit`

The stage inside the player panel, and where a picture of a given shape lands on it.

**The fit is a value rather than arithmetic inside a `body`** so the behaviour is a test rather
than a screenshot: at any aspect ratio the picture keeps its shape, stays inside the stage, sits
centred, and touches the edge that binds it. `RewindPage` asks it for the picture's display size;
the controls that belong to the picture are not overlaid on it any more — they sit in
`RewindStageControlBar` on the glass beneath it — so nothing else needs the picture's rect.

## extension `View`

### `rewindHeaderPanel(width: CGFloat)`

Rewind's header, on the app's one glass and on the shared lane.

Clipped to the corner before the glass goes on: the recovery banner is a full-bleed warning
wash, and an unclipped background paints straight over the squircle and out onto the wallpaper.

### `rewindPlayerPanel(width: CGFloat)`

Rewind's player — the stage and the track as one object — with the gap that keeps it and the
header reading as two.

It fills the height it is offered because the picture does: a stage sized to its content would
leave the track floating in the middle of the window on a tall display.
