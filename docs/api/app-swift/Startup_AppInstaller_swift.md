# `AppInstaller.swift`

<small>`Startup/AppInstaller.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Startup/AppInstaller.swift)</small>

## enum `AppInstaller`

Moves the app into /Applications when it is launched from a mounted DMG or an
App Translocation mount, then relaunches the installed copy.

Running off the DMG is what produced the beta-user trio of bugs this fixes:
- App Translocation gives the bundle a randomized path/identity every launch,
so TCC grants (Screen Recording, System Audio) never stick — System Settings
shows the "omi" toggle ON while `CGPreflightScreenCaptureAccess()` returns
false for the running copy, and onboarding keeps re-asking.
- "Reset onboarding" relaunches via `open <bundlePath>`, which for a DMG-resident
bundle re-reveals the DMG's "Drag to Applications to install" Finder window.
- Sparkle updates fail on the read-only volume.
