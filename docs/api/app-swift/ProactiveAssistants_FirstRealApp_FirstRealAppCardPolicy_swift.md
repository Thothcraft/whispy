# `FirstRealAppCardPolicy.swift`

<small>`ProactiveAssistants/FirstRealApp/FirstRealAppCardPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/FirstRealApp/FirstRealAppCardPolicy.swift)</small>

## enum `FirstRealAppCardState : String, Equatable, CaseIterable`

Where this install stands with respect to the one-time "I can see …" card.

Three states have to be distinguishable and only two of them are values, so
*absent* carries the third: this build has never looked at this install.
A single `Bool` cannot do that — `false` would be indistinguishable from
"never written", which is exactly the ambiguity that made the launch-at-login
V1 migration re-enable a setting the user had turned off.

## enum `FirstRealAppCardPolicy`

Pure, clock-free decision layer for the first-real-app tap-to-ask card.

The card fires **exactly once per fresh install** — the first time the user
brings a real (non-Omi, non-system-UI) app to the front after onboarding —
and never at all for someone who was already onboarded when this build
arrived. Getting that wrong in either direction is expensive: firing twice
makes the notch feel like an ad, and firing for a two-year user teaches them
to ignore the surface. So the whole thing decides here, with no clock, no
`UserDefaults`, and no window server, and the coordinator only supplies
inputs and performs effects.

## enum `Suppression : String, Equatable, CaseIterable`

Why a candidate card did not fire. Closed set; every case is reachable.

## enum `Decision : Equatable`

## struct `Input : Equatable`

Everything the fire/don't-fire decision depends on, gathered by the caller.

## enum `InstallGate : Equatable`

What the once-per-install gate should persist, if anything.
