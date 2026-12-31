# `APIClient+AuthPolicy.swift`

<small>`APIClient+AuthPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/APIClient+AuthPolicy.swift)</small>

## extension `APIClient`

## struct `RequestAuthPolicy : Sendable`

Controls retry and session invalidation at the authentication boundary.
Owner-bound requests also reject responses that arrive after an account
switch, even when the original credential was otherwise valid.
