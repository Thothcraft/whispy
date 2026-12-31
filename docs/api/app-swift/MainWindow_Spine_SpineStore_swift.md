# `SpineStore.swift`

<small>`MainWindow/Spine/SpineStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Spine/SpineStore.swift)</small>

## class `SpineStore : ObservableObject`

### `apply(request: QueryShellRequest)`

The shell's request: the term, the chip, the time window. Cheap enough to call on every
keystroke, because it only re-runs the filter pass.

### `density(for dayID: Date)`

The hour histogram for one day, normalised to its own busiest hour.

Normalised per day rather than across the account: the rail is a picture of *that* day's
shape, and scaling it against a record-breaking day months ago would flatten every ordinary
day into a straight line.

### `momentCount(for dayID: Date)`

How much screen capture a day holds — `nil` until that day has actually been read.

The two absences look identical in `screen` and are not the same claim. A day whose read came
back empty is deliberately not stored (so a scroll never re-queries it forever), and a day that
is still sitting in `screenQueue` is not stored yet either. Collapsing both to `0` is what let
the rail print a confident "0 screen moments" for a day it had not looked at. `loadedScreenDays`
already knows the difference; this is it, told.
