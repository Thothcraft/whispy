# `ShortcutSettings.swift`

<small>`FloatingControlBar/ShortcutSettings.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/ShortcutSettings.swift)</small>

## class `ShortcutSettings : ObservableObject`

### `updateAskOmiRegistration(enabled: Bool, shortcut: KeyboardShortcut)`

Keeps the registration owner from observing a half-applied Ask Omi selection.
The individual published values still update for SwiftUI, but the hotkey owner
receives one notification only after both persisted values are final.

### `shouldSpeakFloatingBarResponse(forVoiceQuery: Bool)`

## struct `KeyboardShortcut : Codable, Hashable`

### `matchesKeyDown(_ event: NSEvent)`

### `matchesKeyUp(_ event: NSEvent)`

### `matchesFlagsChanged(_ event: NSEvent)`

## enum `PTTTranscriptionMode : String, CaseIterable`

Push-to-talk transcription mode.
