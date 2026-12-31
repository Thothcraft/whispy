# `FloatingControlBarView.swift`

<small>`FloatingControlBar/FloatingControlBarView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingControlBarView.swift)</small>

## enum `ShortcutHintLayout`

## enum `FloatingChatPTTOverlayPolicy`

A chat surface replaces the compact notch waveform, so recording must keep
its own visible projection while the conversation is open. This is derived
entirely from reducer-owned presentation state; it does not create another
PTT lifecycle owner.

## enum `NotchIdleTapRoute`

Routes an idle notch click through the main chat's sole window authority.
Voice and an already-presented floating conversation own their respective
surfaces and must not be displaced by a late notch click.

## enum `NotchChromeLayout`

## struct `FloatingControlBarView : View`

Main floating control bar SwiftUI view composing all sub-views.

## Functions

### `path(in rect: CGRect)`

### `body(content: Content)`

### `beginAddressing()`

Detection now only prefills the field: the owner still confirms or
replaces the address before anything is sent, which is what keeps a
mis-identified participant from being emailed by one click.
