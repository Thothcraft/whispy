# `SpineStream.swift`

<small>`MainWindow/Spine/SpineStream.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Spine/SpineStream.swift)</small>

## class `SpineViewport : ObservableObject`

### `report(dayID: Date, hour: Int)`

## enum `SpineLayout`

## struct `SpineStream : View`

## struct `SpineEmptyCopy : Equatable, Sendable`

The two lines an empty spine shows, resolved from state rather than assembled in a `body`.

The rule worth stating: **"nothing matched" is a claim about the corpus, and it may only be made
once the corpus is whole.** While pages are still arriving, an empty result is an unfinished
answer, and saying so is the difference between a search surface you can trust and one that
quietly under-reports the account.

## struct `SpineDayHeader : View`

The one place in this system where uppercase and positive tracking are justified: a header pinned
over moving content has to read as chrome rather than as the first line of the day.

It is also the day's **disclosure**. The whole band is the target rather than the chevron alone —
an 11 pt glyph is a small thing to hit repeatedly, and nothing in this header is selectable text,
so there is nothing for a click to be taking away. The chevron on the trailing edge is what says
the band is a control at all; the count beside the title is what makes a folded day still worth
having on screen.

## struct `SpineLoadMoreFooter : View`

The manual door to the next page, for the case where the background fill is not running.

It no longer fetches itself the moment it appears. That trigger was how the spine paged at all,
and it made the footer's mere presence a side effect — a folded spine, or a short filtered one,
would put it on screen and page the account away behind a surface with nothing on it. Now that
hydration owns the paging, the footer is only ever a button, which is also the only shape a
keyboard and automation can reach reliably.

## struct `SpineCorpusNote : View`

One quiet line at the foot of the spine saying how much of the account is in it.

Two rungs of type on glass, so this is `Ink.secondary` and never a third rung (INV-UI-1).
