# `OnboardingGlassChrome.swift`

<small>`Onboarding/OnboardingGlassChrome.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/OnboardingGlassChrome.swift)</small>

## enum `OnboardingGlass`

First-run chrome's numbers and state colours, as values rather than as statements inside a view.

Pure functions of state for the same reason `GlassShell`'s are: it puts "an inactive dot really is
fainter than the current one" and "Reduce Motion really flattens the step transition" inside reach
of a hermetic test, and leaves each step view with no chrome judgement of its own.

## extension `AnyTransition`

## struct `OnboardingProgressBand : View`

The strip at the foot of a first-run card that progress dots occupy.

**A `VStack` sibling of the column, never an overlay on it** — see the file header. It keeps
`InkLayout.progressBandHeight` whether or not this step draws dots, so every step's column is
offered the same room and the copy does not shift between cards.

`total` of zero draws an empty band rather than nothing, which is the case that keeps the
reservation honest on a step with no dots.

## extension `View`

### `onboardingCard()`

A first-run card: **the glass itself** — material, scrim, the 22 pt corner, the faint edge and
the one ambient shadow — with the panel's light appearance pinned on top of it.

**It was a `glassCard` — a wash and a hairline — and that was correct for exactly as long as the
window had a ground.** `ShellGlassGround` installed an `InkGlassView` as the window's
`contentView`, so a first-run card floated on a full-bleed slab of glass and painting a second
scrim on it would have spent the passthrough budget twice. `ShellWindowChrome` retired that
slab; every other destination was handed its own panel in the same change (`PageGlassLane`) and
this one was not. A wash is not a surface: `Ink.rowFill` is 4.5% of `labelColor`, so over a
bright photograph of a city it leaves the ground *the photograph*, and the reported defect is a
faint rounded outline with near-black type on skyline inside it.

So it is `inkGlassPanel` — the shared panel, at the shared corner, with the one ambient shadow —
and **never that plus a second wash**. Cards drawn *inside* this one stay `glassCard`: a wash on
a ground is a card, a wash on a desktop is nothing.

`glassContent()` because a first-run screen is reached before any navigation stack has pinned
the appearance for it. Without that pin, a machine in Dark Mode resolves `Ink.primary`
near-*white* onto the light panel and the whole card disappears — which is exactly the failure
this conversion exists to end.

### `onboardingColumn(maxWidth: CGFloat = InkLayout.contentMaxWidth)`

The copy column of a first-run step: the reading measure, centred, with the page padding.

`InkLayout.contentMaxWidth` is the measure `prose` was sized against — wider is not more
generous, it is a longer distance for the eye to travel back along.

### `onboardingScreen(maxWidth: CGFloat = InkLayout.contentMaxWidth)`

A whole first-run **screen**: the copy column, on the card, floating in the middle of the window.

Sign-in and session recovery are one column each rather than a chat thread, but they are the
same object as the onboarding card — a piece of glass on the user's desktop — and they lost
their ground in the same change. Composed here rather than restated at two call sites so the
three first-run screens cannot drift into three corners, three insets and three shadows.

The card hugs the column; the outer frame only centres it. A first-run screen that stretched
the panel to the window would be the full-bleed window ground reintroduced under another name,
which is the thing `ShellWindowChrome` exists to have removed.
