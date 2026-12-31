# `PageQueryToolbar.swift`

<small>`MainWindow/Components/PageQueryToolbar.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/PageQueryToolbar.swift)</small>

## enum `PagePanelVerticalRhythm`

The compact vertical rhythm shared by every destination panel.

Each gap has exactly one owner: the destination owns the navigation-to-
surface gap, the panel owns its top inset, the preceding control row owns
the row gap, and content owns the final eight points before its first item.
This prevents adjacent views from stacking otherwise reasonable padding.

## enum `PagePanelFirstRowMetrics`

## extension `View`

### `pagePanelFirstRowInsets()`

### `pagePanelSubsequentRowInsets()`

A refinement row below Brain navigation. Navigation already owns the six
points between rows, so this row only owns horizontal alignment.

### `pagePanelToolbarInsets(isBelowNavigation: Bool)`

## struct `PageQueryToolbar <Refinement: View, ActiveFilters: View, Actions: View>: View`

Shared chrome for the controls that refine a page's search results.

Search remains in the product-wide search panel. This row belongs to the
content it changes and gives filters, sorting, modes, and actions distinct
positions instead of rendering all of them as an undifferentiated chip row.

## extension `PageQueryToolbar where ActiveFilters == EmptyView`

## struct `PageQueryControlLabel : View`

A labelled value used as a Menu or Button label in `PageQueryToolbar`.
The dimension is always visible so values such as "All" and "Default" do
not force users to infer what they control.

## struct `PageQueryActionLabel : View`

Textual action chrome for page-level operations. Primary actions invert the
shared ink; secondary actions retain the neutral chip treatment.

## struct `PageMoreMenu <Content: View>: View`

The page toolbar's "More" menu: `[secondary…] [More] [primary]`.

A `Menu` label inherits the surrounding accent tint, and a tint on the label itself does not
reach the menu's own rendering, so the neutral ink has to be set on the `Menu`. Every page uses
this rather than rebuilding the menu, so none of them can drift back to a blue "More".

## struct `PageActiveFilter : Identifiable`

A filter value and the action that removes it. Keeping these as data lets
the strip progressively collapse values into one `+N` menu instead of
wrapping the page header or clipping the selected value.

## struct `ActivePageFilterStrip : View`

## struct `ActivePageFilterChip : View`

One removable value in the single active-filter row shared by list pages.
