# `NotchCardVoiceDelivery.swift`

<small>`FloatingControlBar/NotchCardVoiceDelivery.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/NotchCardVoiceDelivery.swift)</small>

## class `NotchCardVoiceDelivery`

### `cardPresented(id: UUID, text: String)`

A card was presented on the notch.

### `voiceSessionDidConnect()`

A newly connected session drains a card shown while nothing was live.

### `voiceSessionDidOpenInputWindow()`

A warm session opened an input window and can now accept injected context — the same
capability signal as connecting, for a send refused while connected-but-idle.

### `resetForTesting()`

Reset for tests that reuse the shared instance.

## struct `Card : Equatable`

One card's worth of context, keyed so the same card is never injected twice.
