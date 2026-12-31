# `CanonicalMemoryAtlasView.swift`

<small>`MainWindow/Pages/MemoryGraph/CanonicalMemoryAtlasView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/CanonicalMemoryAtlasView.swift)</small>

## extension `Notification .Name`

## struct `CanonicalMemoryAtlasTabView : View`

Memory hub presentation of the atlas.

The hub already owns navigation chrome (the Memory menu selects the
destination), so this variant renders the surface full-bleed instead of
stacking the page's own back/title bar underneath the hub bar. It is the
assertion-backed counterpart to `MemoryGraphPage`, which fills the same tab
for users still on the legacy graph.

## class `PassiveEventView : NSView`

## class `Coordinator`

### `installMonitor()`

### `removeMonitor()`

## enum `MemoryAtlasExportPreview`

### `rand()`

## Functions

### `nameBoxes(hiding hidden: Set<String>)`

### `standingOn(_ islands: [MemoryAtlasNeighbourhoodLabels.Placed])`

Entities standing on ground the map has named. Inside a place, its own
entities are the subject and they keep their names.

Every visible entity against every island's outline is a hundred
thousand edge crossings a frame, and this runs twice. The bounding box
settles almost all of it in four comparisons: a territory covers a small
part of the map, so nearly every entity is nowhere near nearly every
island.

### `makeCoordinator()`

### `makeNSView(context: Context)`

### `updateNSView(_ nsView: PassiveEventView, context: Context)`
