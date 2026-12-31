# `GlassPageStates.swift`

<small>`MainWindow/Components/GlassPageStates.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/GlassPageStates.swift)</small>

## enum `GlassPageState`

The three states a page body is in before it has rows to show: loading, failed, and empty.

Each used to be drawn per page, and the pages disagreed about everything a reader compares across
them: glyph sizes of 28, 32, 36, 40 and 48; a heading-weight title on one page and a medium one on
the next; three different error glyphs; and seven styles of "Try Again". These are the one
version. A page that needs a state picks one of these and a `placement`; it does not draw its own.

## enum `GlassPageStatePlacement : Equatable`

Where a state sits, which decides how much room it claims.

## struct `GlassEmptyState <Actions: View>: View`

"There is nothing here yet", or "nothing matches". Actions, when there are any, are
`OmiButtonStyle(.secondary, size: .compact)` buttons ("Clear Search") or one `.primary` when the
action is how the page gets its first row ("New Memory").

## extension `GlassEmptyState where Actions == EmptyView`

## struct `GlassErrorState : View`

A load that failed and can be tried again. One glyph, one title rung, one "Try Again".

## struct `GlassLoadingState : View`

A page's first load. One spinner size and one text style.

Spinner sizes across the app follow one convention: a page-state spinner is this view at the
regular control size; every inline spinner (in a button, row, toolbar or field) is
`ProgressView().controlSize(.small)`. Never `.scaleEffect` a `ProgressView` — it blurs the
rasterised arcs and leaves the layout frame at the unscaled size. A skeleton is allowed where
the page already draws one (Apps' shimmer grid), since it previews the layout that will land.

## Functions

### `body(content: Content)`
