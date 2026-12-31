# `SpineRowViews.swift`

<small>`MainWindow/Spine/SpineRowViews.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Spine/SpineRowViews.swift)</small>

## enum `SpineMetrics`

The one grid every row is laid out on.

## struct `SpineRowView : View`

One spine row: its place on the clock, then whatever it is.

## struct `SpineConversationRow : View`

The dominant row. A tile, a title, what it produced, and a star.

## struct `SpineStarButton : View`

The one accent in the spine, on the one thing that is actionable and is not already a button.

Hidden at rest and revealed on hover — except when it is on, because a starred conversation has
to say so whether or not the pointer is anywhere near it.

## struct `SpineMemoriesRow : View`

What the conversation above this taught Omi. A sentence with a tick beside it — not a card,
because a memory is one line and a card around one line is a box around a sentence.

## struct `SpineTasksRow : View`

Tasks use the same quiet inline hierarchy as memories.

## struct `SpineMomentsRow : View`

What was on screen, as a strip. Horizontally scrolling rather than wrapping, so a busy hour
never pushes the next conversation off the page.

## struct `SpineStripFade : View`

The mask that turns a clipped strip into a strip with more to the right of it.

The same technique the Rewind results panel already uses for its bottom edge
(`RewindSearchScrollFade`), turned on its side — deliberately the same idea rather than a second
opinion. **A mask and not an overlay, because the panel is glass**: there is no opaque colour to
fade a gradient *to*, and painting one would put a grey band down the frosting. Fading the
content's own alpha lets the sliced tile dissolve into the glass the panel is made of.

Applied unconditionally, for the reason `glassScrollFade` documents: a conditional modifier
changes the scroll view's identity every time the strip grows past one screenful, which throws
away the scroll position mid-scroll.

## struct `SpineMomentTile : View`

One frame. Decoded downsampled and cached by `RewindThumbnailLoader`, never at full resolution —
a spine over a week of capture would otherwise decode gigabytes to draw 118 pt tiles.

## struct `SpineBrainMapRow : View`

The end of a day's memories: a modest card, filed under them.

Deliberately not a destination. It is the smallest true statement about the day's memories with
a way into the surface that owns the graph, which is where the answer actually lives.

## struct `SpineBrainMapGlyph : View`

A little graph, drawn rather than shipped as an asset so it inherits the ink of whatever ground
it lands on.
