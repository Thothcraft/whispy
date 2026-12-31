# `RewindPlaybackChrome.swift`

<small>`Rewind/UI/RewindPlaybackChrome.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/RewindPlaybackChrome.swift)</small>

## class `RewindTrackWindowModel : ObservableObject`

### `needsAdoption(of newRange: ClosedRange<Double>)`

Whether `adopt` would change anything. Read from inside a SwiftUI update pass, where calling
`adopt` itself would publish mid-pass.

### `adopt(range newRange: ClosedRange<Double>, initialWindow: ClosedRange<Double>? = nil)`

Adopt the database's global bounds without forcing the viewport to show all of history at once.
The first adoption starts at the already-loaded recent range; later bound extensions preserve
the user's viewport.

### `zoom(in zoomingIn: Bool)`

Zoom by a factor about the window's own centre, which is what a button press means when there is
no pointer position to anchor to.

### `pan(deltaX: CGFloat, deltaY: CGFloat, pointsPerSpan: CGFloat = 600)`

Pan continuously through time. AppKit reports a rightward content gesture as a negative
horizontal delta, while the established wheel convention reports scrolling down/newer as a
positive vertical delta, so the two dominant-axis paths intentionally have opposite signs.

### `center(on instant: Double)`

Move the current viewport to an instant without changing its zoom level.

### `reveal(_ instant: Double)`

Keeps an instant inside the visible window, so stepping frames with the arrow keys cannot walk
the playhead off a zoomed track.

## struct `RewindTrackRepresentable : NSViewRepresentable`

Hosts `RewindTrackNSView` inside the SwiftUI chrome.

The derived shapes — capture instants, app names, contiguous blocks — are cached on the coordinator
and rebuilt only when the capture list actually changes. Recomputing them in `updateNSView` would
walk a day of rows on every scrub step, which is the shape of the cost this rebuild exists to
remove.

### `makeCoordinator()`

### `makeNSView(context: Context)`

### `updateNSView(_ view: RewindTrackNSView, context: Context)`

## class `Coordinator`

### `refresh(_ screenshots: [Screenshot])`

## struct `RewindTrackBar : View`

The track plus the height the badges and hour labels need.

## enum `RewindAppStep`

One app stretch at a time: where the previous and the next stretch begin, as a pure function so
the stepping is a test rather than a click.

## enum `RewindStageControlBarLayout`

Where the row of controls under the picture sits, as values a test can hold rather than literals
inside a `body`.

The row shares the stage's horizontal inset and the track's, so the pill's leading edge, the
stage's leading edge and the track's leading edge are one line down the panel. A row inset
differently from the objects above and below it reads as belonging to neither.

## struct `RewindStageControlBar : View`

The row on the glass directly under the picture: the date pill at the leading edge, the
previous/next app circles in the centre, the zoom cluster at the trailing edge.

**Nothing sits on the photograph any more.** The pill and the zoom cluster used to live in the
picture's bottom corners and the app-step chevrons on its left and right edges — all of them
over whatever the capture happened to show there, a menu bar, a status line, the very text
someone scrubbed to. A control over the content it hides is a control in the wrong place, so
the whole set is one row beneath the picture, and the picture is only the picture.

**On the panel, so on the panel's fills.** Over a photograph these controls needed a system
material to stay legible against any colour a capture could show. Under the picture they are on
`InkGlass` like every other control on a content page, and a material stacked inside the panel
is exactly the muddy second glass `GlassContentChromeTests` forbids — so every control here is
`Ink.rowFill` under a hairline, the same dress as the rest of the page's chrome. The app-step
buttons are the same circle as the zoom buttons, not a taller chip: one shape for one row.

## struct `RewindTrackFooter : View`

The line under the track: what is on screen, and how to move.
