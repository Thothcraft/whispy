# `OmiApp.swift`

<small>`OmiApp.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/OmiApp.swift)</small>

## enum `LaunchMode : String`

Determines which UI to show based on command-line arguments

## class `AuthState : ObservableObject`

### `update(isSignedIn: Bool, userEmail: String? = nil)`

### `transition(to phase: AuthSessionPhase)`

## struct `OMIApp : App`

## class `AppDelegate : NSObject, NSApplicationDelegate, NSMenuDelegate, NSMenuItemValidation, @unchecked Sendable`

### `applicationWillFinishLaunching(_ notification: Notification)`

### `applicationDidFinishLaunching(_ notification: Notification)`

### `menuWillOpen(_ menu: NSMenu)`

### `menuDidClose(_ menu: NSMenu)`

### `applicationShouldTerminateAfterLastWindowClosed(_ sender: NSApplication)`

### `applicationShouldHandleReopen(_ sender: NSApplication, hasVisibleWindows flag: Bool)`

### `applicationWillTerminate(_ notification: Notification)`

### `applicationDidBecomeActive(_ notification: Notification)`

## Functions

### `shouldSkipOnboarding()`

Check for --skip-onboarding flag to bypass onboarding during development
