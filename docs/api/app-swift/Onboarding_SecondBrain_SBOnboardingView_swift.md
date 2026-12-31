# `SBOnboardingView.swift`

<small>`Onboarding/SecondBrain/SBOnboardingView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/SecondBrain/SBOnboardingView.swift)</small>

## enum `SBOnboardingRepository`

## enum `SBOnboardingPanelLayout`

## struct `SBOnboardingView : View`

The Second Brain conversational onboarding — a chat with Omi that streams
word-by-word and performs real side-effects. Replaces the legacy wizard.

**It paints exactly one ground, and that ground is the app's glass.** A full-bleed dune photograph
under a black gradient used to sit behind this card, and every label on the very first screen a
new user reaches had to be white to survive it. The art is gone and the type is near-black:
blurred desktop, one card, two rungs of ink.

The card itself was `Color.white.opacity(0.05)` over `.ultraThinMaterial`. That is *within-window*
vibrancy — it frosts the app's own content rather than the desktop — so it was never the same
material as the panel around it. It became a bare wash-and-hairline `glassCard`, which was right
while `ShellGlassGround` made the whole window one slab of glass and a second scrim would have
spent the passthrough budget twice. `ShellWindowChrome` retired that slab and handed every other
destination its own panel (`PageGlassLane`); this card was missed, so a wash over nothing left the
user's wallpaper as the ground and the copy unreadable over a bright photograph. It is
`onboardingCard()`, which is `inkGlassPanel` — the one shared piece of glass, once.

## Functions

### `sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ())`

### `placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ())`
