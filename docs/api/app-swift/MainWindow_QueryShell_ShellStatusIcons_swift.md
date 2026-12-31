# `ShellStatusIcons.swift`

<small>`MainWindow/QueryShell/ShellStatusIcons.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/QueryShell/ShellStatusIcons.swift)</small>

## struct `ShellStatusDot : View`

The live-state dot on a wordless control.

**The ring makes the mark visible; the fill says which state it is.** Those are two different jobs
and the shipped dot conflated them, which is why the cluster read as "two identical buttons with
two identical badges".

`Ink.listeningGreen` and `Ink.errorRed` are `systemGreen` and `systemRed`, and on this panel
neither of them can carry visibility on its own: measured against the glass ground over the two
desktops that bound the range, green lands at **1.28:1** and red at **1.25:1** over a black
desktop. That is not a tuning problem — it is what a saturated mid-luminance hue does against a
light ground, and no alpha fixes it. So visibility is the *ring's* job (WCAG 2.1 SC 1.4.11 asks
for 3:1 on a graphic's **boundary**), and the hue is left free to do the only thing it is good at,
which is naming the state.

Two things follow, and both are the opposite of what shipped:

- **The ring is ink, not ground.** It was `Ink.surface` — the panel's own colour — on the theory
that a halo of the ground separates the dot from whatever is under it. But this panel is pinned
light, so the ground is light over *both* desktops (152/255 and 243/255) and a light halo on it
measures 2.61:1 and 1.10:1: invisible exactly where it was needed. An edge that separates a mark
from a light ground has to be darker than the ground, so it is `Ink.primary` at the weight that
clears 3:1 on the darker of the two.
- **The ring is drawn outside the fill, not inside it.** `strokeBorder` insets, so a 1.5 pt ring on
the fill's own 6.5 pt frame left **3.5 pt** of colour — a little over a third of the 9.5 pt slot
the layout reserves, and the reason the state read as a speck. The numbers below are unchanged
from the ones that shipped; they are simply now the numbers that render.

## struct `ShellStatusSlash : Shape`

The diagonal a control wears whenever its capability is **not running** — switched off, or blocked.

**Hand-drawn rather than taken from SF Symbols, because half the pair does not exist.** `mic.slash`
ships; `display.slash` does not (checked on the SDK this builds against). The choices were an
inconsistent cluster — Apple's slash on one control, something else on the other — or changing the
screen glyph to whichever symbol happens to have a `.slash` sibling, which is the tail wagging the
dog and would also put the two adjacent silhouettes back in play. One drawn mark used by both keeps
the cluster's rule intact: the same state wears the same mark on every control.

**It also keeps the base glyph exactly intact, which the SF variants do not.** `mic` → `mic.slash`
is a different symbol whose mic body is redrawn around the diagonal; an overlay leaves `mic`
literally unchanged underneath and only adds ink. That is the whole distinction between this and
the `waveform`/`mic` swap the header rejects, and it is what the legibility test measures.

Geometry is expressed as fractions of the glyph, never as points, so the mark tracks the glyph at
every Dynamic Type scale `scaledFont` produces instead of staying 13 pt on a 25 pt symbol.

### `path(in rect: CGRect)`

## enum `ShellStatusGlyph`

One glyph per capability, chosen here rather than inline so a test can assert the rule the header
states: the glyph is the control's *name*, and a name does not change — in any state.

## enum `ShellStatusTooltip`

What a wordless control says when you hover it, and what VoiceOver reads.

**It leads with the capability's name.** The shipped strings opened with the *state* — "Listening
— In meeting", "Not listening" — which answers a question the user can only be asking if they
already know which control they are pointing at. On a cluster whose entire premise is that the
labels were removed, the tooltip is the one place the label still exists, so it has to start by
being the label: **Audio**, **Screen**. The state follows it, then what to do about it.

Free functions over plain values rather than computed properties on the view, so the wording is
reachable from a test without standing up an `AppState`.

## struct `ShellStatusIconButton : View`

One wordless control: a glyph, the off-slash when its capability is not running, its state dot, and
the sentence the two marks are short for.

## struct `ShellStatusIcons : View`

Microphone and screen capture — the two live-state controls of the top bar's right cluster.

The settings gear sits beside them but is deliberately *not* in here: it is navigation, not
capture, and `TopNavigationBarLayout` pins it to the lane's trailing edge as its own slot so the
two capture icons can shrink and reflow without the way out of the page moving.
