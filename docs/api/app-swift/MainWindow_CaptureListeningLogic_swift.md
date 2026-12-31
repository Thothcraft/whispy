# `CaptureListeningLogic.swift`

<small>`MainWindow/CaptureListeningLogic.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/CaptureListeningLogic.swift)</small>

## enum `CaptureListeningLogic`

## enum `ListeningModeSelection : Equatable`

What choosing `requested` from the mode menu does, decided without touching anything.

## struct `ListeningModeEffects`

The side effects of a selection, injectable so a test can run the production path without
raising the TCC prompt or rewriting the user's recording mode.
