# `FirstRealAppCardCoordinator.swift`

<small>`ProactiveAssistants/FirstRealApp/FirstRealAppCardCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/FirstRealApp/FirstRealAppCardCoordinator.swift)</small>

## protocol `FirstRealAppCardScheduledWork : AnyObject`

A cancellable piece of future work. One protocol for the dwell delay and the
card timeout so both are driven by the same injected clock in tests — no
`Task.sleep`, no wall-clock waits, and no 60-second unit test.

## protocol `FirstRealAppCardScheduling`

## struct `FirstRealAppCardMainQueueScheduler : FirstRealAppCardScheduling`

## class `FirstRealAppCardCoordinator`

### `start()`

Run the install gate, then start watching for the first real app — as soon
as onboarding is complete, which may be now or may be several minutes from
now. Observing the completion rather than reading it once at launch is the
whole difference between the card working on a fresh install and never
firing at all: at launch on a first run, onboarding has not finished.

### `stop()`

### `beginObservingActivationsIfReady()`

Idempotent: the defaults observer fires on every write, and only the first
one that finds onboarding complete installs anything.

### `handleActivation(bundleIdentifier: String?, appName: String?)`

Dwell, then re-verify. An activation alone is not "the user opened this" —
⌘-Tab passes through several apps — and the app in front three seconds
later is the one the copy has to name.

### `handleCardTapped(prompt: String)`

The user tapped the card. The bar has already dismissed it and recorded
its own click event; this opens the chat with the question waiting in the
composer, focused and unsent.

### `handleCardDismissed()`

The user closed the card with ✕.

## struct `Environment`

The app-wide switches one decision depends on, read together at decision
time and injected so tests never touch process-wide state.
