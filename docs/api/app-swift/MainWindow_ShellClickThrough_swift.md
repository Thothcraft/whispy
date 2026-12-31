# `ShellClickThrough.swift`

<small>`MainWindow/ShellClickThrough.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ShellClickThrough.swift)</small>

## enum `ShellClickThroughPolicy`

Pure policy: which points of the shell window own the pointer.

## class `ShellMouseInterceptionSync`

### `detach()`

Restores the ordinary always-interactive window before the sync goes away (e.g. the
automation harness snapshots/restores presentation): a window left with
`ignoresMouseEvents == true` and nobody updating it is unreachable.

### `sync()`
