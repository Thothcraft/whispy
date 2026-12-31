# `IntegrationValueSection.swift`

<small>`IntegrationNudges/IntegrationValueSection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/IntegrationNudges/IntegrationValueSection.swift)</small>

## struct `IntegrationValueSection : View`

"What you get" — the concrete case for one integration, rendered from the
same catalog the proactive nudge reads.

Before this existed, a connector sheet said one line ("Import email history
and follow-ups") and then showed a Connect button. That is a description of
a mechanism, not a reason. This section names three things the user can do
afterwards that they cannot do now, and states plainly what Omi reads — so
the decision is informed from either entry point, the Apps tab or a nudge.
