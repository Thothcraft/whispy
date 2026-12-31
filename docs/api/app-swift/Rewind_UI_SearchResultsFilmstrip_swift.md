# `SearchResultsFilmstrip.swift`

<small>`Rewind/UI/SearchResultsFilmstrip.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/SearchResultsFilmstrip.swift)</small>

## struct `RewindSearchResultsPanel : View`

Everything found, and the one control that narrows it.

## extension `RewindSearchResultsPanel`

## struct `RewindSearchResultsSurface : View`

The results panel, sized to the room the page actually gives it.

The `GeometryReader` is here and not in the page for the reason every other number on this
surface is here: "how tall may the body be" is the panel's own question, and a page that had to
compute it would be a second opinion about `RewindSearchLayout`'s clamp. It reports the room
offered, and the panel subtracts its own header and margins from it.

## struct `RewindSearchPanelHeightKey : PreferenceKey`

The results panel's measured height, on its way up to whatever sizes it.

A preference and not a constant because the panel is content-sized: an empty answer and a page of
cards are 400 pt apart, and a panel sized for one of them is wrong for the other in a way the user
sees immediately.

## struct `RewindSearchScrollFade : View`

The mask that turns a clipped body into a body with more below it.

**A mask and not an overlay, because the panel is glass**: there is no opaque colour to fade a
gradient *to*, and painting one would put a grey band across the frosting. Fading the content's
own alpha lets the sliced row dissolve into the same glass the panel is made of, which is what
says "this continues" rather than "this was cut".

A `fade` of zero is the identity mask and is drawn deliberately rather than by leaving the
modifier off: a conditional modifier would change the scroll view's identity every time a query
grew past one screenful, which throws away the scroll position mid-scroll.

## struct `RewindSearchSection <Content: View>: View`

A small uppercase, letter-spaced, low-emphasis header over its content.

Uppercase with tracking is the one place this surface adds letter-spacing to reading type, and it
is legitimate here for the reason it is legitimate in every native inspector: at this size an
all-caps run closes up and stops being scannable without it. The size sits at
`InkType.minimumSize`, and the colour is `Ink.secondary` — the bottom rung glass carries.

## struct `RewindSearchEmptyNote : View`

What a section says when it is empty. One sentence, in the step that carries sentences.

## struct `RewindSearchChip <Leading: View>: View`

One filter pill: a glyph, a word, a very light fill and a very subtle edge.

## struct `RewindSearchAppTile : View`

The app filter is icons, not pills — a large rounded app icon with its name under it.

Different in kind from a chip on purpose, and the reference is right about why: a person
recognises an app by its icon faster than they read its name, so at 46 pt the icon *is* the
control. The name under it is the caption, truncated to one line.
