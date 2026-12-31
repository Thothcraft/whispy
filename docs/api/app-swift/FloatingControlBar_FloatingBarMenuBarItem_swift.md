# `FloatingBarMenuBarItem.swift`

<small>`FloatingControlBar/FloatingBarMenuBarItem.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarMenuBarItem.swift)</small>

## enum `FloatingBarMenuBarItem`

The status-bar menu's "Show Floating Bar" / "Hide Floating Bar" item.

The notch's Hide control persists `isEnabled = false`, which removes the bar entirely; before
this item the only ways back were Push-to-Talk (which not everyone uses) and a Settings switch
several clicks deep. The menu bar icon is always there, so the way back lives in its menu,
driving the same preference and the same `show()` / `hide()` the Settings switch uses.

## class `FloatingBarMenuBarItemController : NSObject, NSMenuItemValidation`

### `validateMenuItem(_ menuItem: NSMenuItem)`
