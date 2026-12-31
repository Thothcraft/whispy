# `RewindTrackGradient.swift`

<small>`Rewind/UI/RewindTrackGradient.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/RewindTrackGradient.swift)</small>

## enum `RewindTrackGradient`

How one track segment's colour meets the next.

Segments used to butt against each other as solid fills, so a day read as a row of hard
colour switches. Adjacent segments now ease into each other: each edge is drawn in the colour
halfway between the two apps, and both segments blend toward that shared colour over a short
run, so the seam is continuous from either side. The body of a segment stays its own colour —
the blend is an edge treatment, not a wash, and a segment's identity is still readable at its
centre.

Pure arithmetic over `RewindActivityBlock`s and colours, so a hermetic test can drive it without
a window server; `RewindTrackNSView` only asks it what to draw.

## struct `Edges : Equatable`

The colours a segment's two edges are drawn in, and how far in each blend reaches.
