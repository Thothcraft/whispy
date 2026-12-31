# `ShellSummon.swift`

<small>`MainWindow/ShellSummon.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ShellSummon.swift)</small>

## enum `ShellSummonPlacement`

The geometry half, with no window and no defaults in it, so every placement decision is a claim a
hermetic test can hold. Multi-display placement is the part that breaks in the field and the part
that is impossible to exercise on a single-screen CI runner, so none of it may live inside AppKit
callbacks.

## enum `ShellFrameMemory`

The remembered frames, as a value.

Split from the coordinator so the encode/decode round trip — the part that silently loses a
display's placement when it goes wrong — is testable without `UserDefaults`.

## enum `ShellSummon`

## enum `ToggleAction : Equatable`
