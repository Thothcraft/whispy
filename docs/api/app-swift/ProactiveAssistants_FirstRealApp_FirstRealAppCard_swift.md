# `FirstRealAppCard.swift`

<small>`ProactiveAssistants/FirstRealApp/FirstRealAppCard.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/FirstRealApp/FirstRealAppCard.swift)</small>

## struct `FirstRealAppCard : View`

The one-time "I can see <App>" card.

Persistent by contract — it is sent with `isPersistent: true` — so the bar's
six-second auto-dismiss never applies. Its exits are the user's (tap, ✕, or
starting push-to-talk) plus the coordinator's own 60-second timeout, and each
one is reported to `FirstRealAppCardCoordinator` so the funnel records
exactly one terminal phase.

It has its own card rather than reusing the generic notification view for one
reason: the generic ✕ goes straight to `dismissCurrentNotification`, which
leaves this feature unable to tell "the user closed it" from "it timed out"
— the two outcomes the activation experiment is measured on.
