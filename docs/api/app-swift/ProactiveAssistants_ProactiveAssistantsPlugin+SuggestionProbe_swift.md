# `ProactiveAssistantsPlugin+SuggestionProbe.swift`

<small>`ProactiveAssistants/ProactiveAssistantsPlugin+SuggestionProbe.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/ProactiveAssistantsPlugin+SuggestionProbe.swift)</small>

## extension `ProactiveAssistantsPlugin`

Automation entry point for the suggestion nudge.

Lives outside `ProactiveAssistantsPlugin.swift` so debug tooling does not grow an
already-oversized product file, and because this is a test seam rather than runtime
behaviour: nothing in the app calls it, only the automation bridge does.

## enum `SuggestionProbePrivacy`

The exclusion predicate the probe's fallback capture must satisfy, factored out so it can
be exercised without a running app or a real screen.
