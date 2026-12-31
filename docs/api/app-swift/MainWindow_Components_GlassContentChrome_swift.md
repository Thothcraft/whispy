# `GlassContentChrome.swift`

<small>`MainWindow/Components/GlassContentChrome.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/GlassContentChrome.swift)</small>

## enum `PageGlass`

The content pages' half of the glass vocabulary. Radii, the two state colours `Ink` does not
carry, and the row/card fills as pure functions of state.

## enum `RowState : Equatable, Sendable`

A row's three states. `selected` outranks `hover` — a row under the pointer that is already
selected must not dim back to the hover wash.

## extension `View`

### `glassContent()`

Marks a view as content *hosted on* the glass panel.

Two jobs, and the second is the one that bites. It paints no background — the glass owns the
ground — and it resolves `Ink`'s dynamic colours in the panel's pinned light appearance. Without
the second, a page on a machine in Dark Mode renders `Ink.primary` as near-*white* onto a
light-pinned panel and the whole page disappears. `inkGlassPanel` pins the same appearance for
the surfaces it draws itself; a page reached through a navigation stack or a sheet does not
always sit inside one, so it says so itself. Idempotent — applying it twice costs nothing.

### `glassMediaMat(cornerRadius: CGFloat = 0)`

The one dark surface a content page is allowed to draw: a viewport onto rendered media.

A screen recording is letterboxed against black by every player ever shipped, and the reason is
not taste — a light mat around a screenshot of a light app hides where the frame ends. So the
full-screen Rewind player keeps its mat, and this is the *only* exemption from "hosted content
paints no background".

It flips the environment to `.dark` rather than hard-coding light-on-black, so `Ink`'s ladder
resolves *up* on the mat: one palette, two grounds, and no second set of colour literals for the
player's transport controls. Anything reading `Ink.primary` inside is white here and near-black
on the glass, which is the correct answer in both places.

### `glassCard(cornerRadius: CGFloat = PageGlass.cardRadius, emphasized: Bool = false)`

A card on glass. See `GlassCardModifier`.

### `glassRow(_ state: PageGlass.RowState, cornerRadius: CGFloat = PageGlass.rowRadius)`

One row of a list on glass.

### `glassChip(isActive: Bool = false)`

A filter chip / badge / tag on glass. Stadium, because every pressable thing in this system is.

### `glassField(cornerRadius: CGFloat = PageGlass.fieldRadius)`

A text or search field on glass.

### `glassFloatingBar(cornerRadius: CGFloat = PageGlass.cardRadius)`

A bar that floats over the scroll — a merge bar, a load-more, a player transport.

This one *is* glass rather than a wash: it sits over moving content, so it needs the material
and the ambient shadow to stay readable as the page scrolls under it.

## struct `GlassPageHeader <Trailing: View>: View`

A page's title block: the heading and the sentence under it, in the two rungs glass carries.
The one page-title style (docs/ux-contract.md §11): subheading semibold over a caption.

## extension `GlassPageHeader where Trailing == EmptyView`

## struct `GlassSeparator : View`

A rule between blocks on glass. `Ink.separator` at 1 px, never a `Divider()` inside a card — a
`Divider` inherits the host window's appearance rather than the panel's pinned one.

## Functions

### `body(content: Content)`
