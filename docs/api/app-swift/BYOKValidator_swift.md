# `BYOKValidator.swift`

<small>`BYOKValidator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/BYOKValidator.swift)</small>

## enum `BYOKValidator`

Per-provider health-check pings for BYOK keys. We never activate the free
plan with a dead key — that's why onboarding/settings reject unverified keys.

Each ping hits the provider's cheapest auth-gated endpoint; any 2xx means
the key is at least authenticated (it may still have billing issues, but
that shows up later as a normal inference error — at least it's not a key
shape problem we could have caught up front).

## enum `Status : Equatable`
