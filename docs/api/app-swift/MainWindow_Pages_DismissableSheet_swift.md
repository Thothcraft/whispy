# `DismissableSheet.swift`

<small>`MainWindow/Pages/DismissableSheet.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/DismissableSheet.swift)</small>

## struct `DismissableSheetModifier <SheetContent: View>: ViewModifier`

A sheet that can be dismissed by clicking outside the content area.
This provides macOS-friendly modal behavior where clicking the dimmed background dismisses the sheet.

### `body(content: Content)`

## extension `View`

## struct `DismissableSheetItemModifier <Item: Identifiable, SheetContent: View>: ViewModifier`

Item-based version of DismissableSheetModifier for optional item bindings.

### `body(content: Content)`
