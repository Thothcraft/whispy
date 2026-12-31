# `ChatQuotaBanner.swift`

<small>`MainWindow/Components/ChatQuotaBanner.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatQuotaBanner.swift)</small>

## struct `ChatQuotaBanner : Equatable`

The 90% / 100% chat-quota warning shown above the chat composer.

A state, not an event: it is derived from the current quota snapshot every
time usage moves, so it needs no scheduling and cannot be missed. The user
can dismiss one, and it stays dismissed only for that threshold in that
billing cycle — crossing the next threshold speaks again.

## class `ChatQuotaBannerDismissals : ObservableObject`

### `dismiss(threshold: Int, cycleID: String)`

Records a dismissal, dropping any from an earlier cycle: only the current
one can still be consulted, so the stored set stays bounded by the number
of thresholds rather than growing for the life of the account.

### `reset()`

## class `ChatQuotaBannerPresentation`

### `record(_ banner: ChatQuotaBanner?)`
