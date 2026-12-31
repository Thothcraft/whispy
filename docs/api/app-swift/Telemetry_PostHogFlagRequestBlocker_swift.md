# `PostHogFlagRequestBlocker.swift`

<small>`Telemetry/PostHogFlagRequestBlocker.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Telemetry/PostHogFlagRequestBlocker.swift)</small>

## class `PostHogFlagRequestBlocker : URLProtocol`

Scoped to the PostHog SDK session. It has no flag authority: Omi serves flags.
Capture, replay and remote configuration continue through their usual paths.
