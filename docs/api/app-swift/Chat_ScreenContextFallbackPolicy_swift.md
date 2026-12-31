# `ScreenContextFallbackPolicy.swift`

<small>`Chat/ScreenContextFallbackPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ScreenContextFallbackPolicy.swift)</small>

## enum `ScreenContextFallbackUnavailable : Equatable`

Why an explicit "what's on my screen?" turn cannot use a fresh live capture
of the screen it is asking about.

## enum `ScreenContextEvidenceSource : Equatable`

Which pixels an explicit current-screen request should present as evidence.

## enum `ScreenContextFallbackPolicy`

Pure, clock-free decision layer for the one surface where "my screen" is
self-referential: a question typed into the main chat window.

The main composer lives in Omi's own window, so a live capture at send time
photographs Omi describing itself — measured at 19% of first screen
questions before the first-real-app card existed to route the moment
elsewhere (`FirstRealAppCardPolicy`). The periodic Rewind capture excludes
Omi's own app by name, which makes the newest frame in its store, by
construction, "what the user was looking at right before they summoned
Omi." Voice and floating surfaces ask while the user is *inside* the other
app, so there a turn-scoped live capture is still the correct subject.

Exactly the shape of `FirstRealAppCardPolicy`: the caller supplies inputs,
this decides, and everything with a clock stays outside (age is passed in,
never read here).
