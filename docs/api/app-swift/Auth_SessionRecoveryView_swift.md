# `SessionRecoveryView.swift`

<small>`Auth/SessionRecoveryView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Auth/SessionRecoveryView.swift)</small>

## struct `SessionRecoveryView : View`

Shown when credentials still exist but launch-time validation could not
complete (for example, offline or a temporarily locked Keychain).
Authenticated product surfaces remain gated until Retry succeeds.

It sits in the same auth entry shell as `SignInView` and wears the same card
(`onboardingScreen`) — one piece of glass on the desktop, since the window itself has no ground —
and spends the same two rungs on it. The glyph and the headline were `.white`, the literal that is
invisible on the light panel, and the sentence under them was `.secondary`, AppKit's own step
rather than the ladder's, which measures 3.95:1 over this surface and fails AA for body text (see
`Ink.secondary`).
