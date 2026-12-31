# `ContextSubjectBindingService.swift`

<small>`ProactiveAssistants/Core/ContextSubjectBindingService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/ContextSubjectBindingService.swift)</small>

## enum `ContextSubjectBindingRetention`

Database-backed replacement for the legacy UserDefaults matcher. Both the
flag-on engine and the flag-off rollback path read the migrated binding row,
so removing the old defaults key does not change today's behavior.
SQL retention rules for subject bindings. Kept separate from the actor so age
and overflow protection remain directly testable without RewindDatabase.

## actor `ContextSubjectBindingService`

### `bindRecentContext(to subject: TaskContextSubject, now: Date = Date())`

### `resolveAndObserve(_ event: TaskLocalContextEvent)`

## enum `ContextSubjectBindingError : Error`

Subject bindings survive retirement of context buckets.
