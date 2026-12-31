# `ChatProvider+OnboardingJournal.swift`

<small>`Providers/ChatProvider+OnboardingJournal.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatProvider+OnboardingJournal.swift)</small>

## extension `ChatProvider`

### `beginOnboardingJournal()`

### `clearOnboardingJournal()`

Delete only setup-owned conversation state. Onboarding is a local-only
journal surface, so this can never enqueue a backend chat deletion or
mutate the user's normal main-chat history.

### `finishOnboardingJournal()`

Leave the setup-only chat surface, purge its local transcript, and restore
the authoritative main-chat projection before the product UI is revealed.
