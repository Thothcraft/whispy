# `CallAudioSnapshot.swift`

<small>`Audio/CallAudioSnapshot.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/CallAudioSnapshot.swift)</small>

## struct `CallAudioProcessSnapshot : Sendable, Equatable`

One audio process that has a bundle id, as read from a single CoreAudio pass.

## struct `CallAudioBrowserWindow : Sendable, Equatable`

Browser window ownership keeps audio corroboration scoped to the same browser family.

## struct `CallAudioSnapshot : Sendable, Equatable`

One off-main probe of call audio, window ownership, and title permission state.

## enum `CallAudioBrowserTitles : Sendable`

When a tick should pay for `CGWindowList`. Titles are the muted-browser
fallback and the only signal on macOS 14.0–14.3; Always mode on 14.4+ only
needs them once a call surface is already holding the mic.

## enum `CallAudioBrowserTitlePolicy`
