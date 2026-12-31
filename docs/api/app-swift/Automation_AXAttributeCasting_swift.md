# `AXAttributeCasting.swift`

<small>`Automation/AXAttributeCasting.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Automation/AXAttributeCasting.swift)</small>

## enum `AXAttributeCasting`

Typed reads of `AXUIElementCopyAttributeValue` results.

The copy call is IPC against a foreign process: `.success` asserts the
attribute was answered, not the value's type. A buggy AX server can answer
`AXFocusedWindow` with a string or `AXPosition` with a non-AXValue, and the
unconditional `as!` casts these replace turned that into a trap inside a
pipeline that walks arbitrary apps' accessibility trees all day.

`as?` does not help here: Swift's conditional cast to a CoreFoundation type
always succeeds without checking the CF type ID, so the only honest gate is
`CFGetTypeID` before the cast.
