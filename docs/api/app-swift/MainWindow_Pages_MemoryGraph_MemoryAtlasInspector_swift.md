# `MemoryAtlasInspector.swift`

<small>`MainWindow/Pages/MemoryGraph/MemoryAtlasInspector.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/MemoryAtlasInspector.swift)</small>

## struct `MemoryAtlasEvidence : Identifiable, Equatable`

One memory backing a selected entity, flattened so the atlas surface does
not depend on the memories layer. The panel renders these directly instead
of navigating away, which is what makes the Brain Map a place you can stay
in while reading what an entity is made of.

## enum `MemoryAtlasInspectorSubject : Equatable`

What the inspector is describing.

The Brain Map has two things worth clicking — the entities and the
connections between them — and both answer the same three questions: what
is this, what does it touch, and which memories produced it. One panel
shape for both keeps traversal continuous instead of making a relationship
a dead end.

## struct `MemoryAtlasDetailPanel : View`

Right-hand inspector for the current selection.

Replaces the "View evidence" jump to Memories: selecting a node used to
change pages, which lost the camera, the time cursor, and the selection.

## struct `MemoryAtlasRelationshipRow : Identifiable, Equatable`

## enum `MemoryAtlasHitTesting`

Picking a painted connection out of the atlas.

Lives outside the view so the two rules that matter — a line is only picked
when the click is genuinely on it, and the nearest one wins — are testable
without a window or a gesture.

## struct `Segment`
