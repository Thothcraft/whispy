# `AuthSessionAttemptFence.swift`

<small>`Auth/AuthSessionAttemptFence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Auth/AuthSessionAttemptFence.swift)</small>

## struct `AuthSessionAttempt : Equatable, Sendable`

A monotonic capability for asynchronous authentication work.

`AuthService` is MainActor-isolated, but its async entry points are
re-entrant. A restore, sign-in, refresh, invalidation, or sign-out can resume
after a newer session operation has already started. This fence lets the
completion prove that it still owns the session before it mutates tokens,
persisted identity, or published auth state.

## class `AuthSessionAttemptFence : @unchecked Sendable`

### `begin()`

### `current()`

### `isCurrent(_ attempt: AuthSessionAttempt)`
