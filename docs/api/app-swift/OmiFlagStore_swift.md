# `OmiFlagStore.swift`

<small>`OmiFlagStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/OmiFlagStore.swift)</small>

## struct `OmiFlag : Sendable, Equatable`

One flag answered by Omi's own flag store (`GET /v1/flags`).

## class `OmiFlagStore : @unchecked Sendable`

The only client flag authority. Missing keys are nil so callers retain their
existing defaults. Refreshes ride identify and the 30-minute screen-task tick;
failures keep the last answer for this account.

### `flag(_ key: String)`

### `value(_ key: String)`

PostHog-shaped value: the variant when set, else the boolean.

### `payload(_ key: String)`

### `reset()`

Sign-out or account switch: another account's answers must not survive.

### `apply(_ fetched: [OmiFlag], generation: Int)`

### `refresh()`
