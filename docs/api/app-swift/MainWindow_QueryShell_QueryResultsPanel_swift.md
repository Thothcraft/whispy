# `QueryResultsPanel.swift`

<small>`MainWindow/QueryShell/QueryResultsPanel.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/QueryShell/QueryResultsPanel.swift)</small>

## struct `QueryShellMatchCount : PreferenceKey`

How many rows the panel body kept. Reported by the body, rendered by the chrome.

## struct `QueryShellCorpusSettled : PreferenceKey`

Whether the body has composed the whole account yet, or is still paging it in.

The corner sentence is a claim about how much Omi is holding, and while hydration is still
walking the account that claim is provisional and visibly climbing — the tester watched it go
5,562 → 7,310 in under a minute. A number that moves under the reader has to say why.

## extension `View`

### `queryShellMatchCount(_ count: Int)`

A panel body says how many rows it kept. The only thing the chrome ever learns about the body.

### `queryShellCorpusSettled(_ isSettled: Bool)`

A panel body says whether what it is showing is the whole account yet.

## struct `QueryResultsPanel <Content: View, TopAccessory: View, Accessory: View, Footer: View>: View`

## enum `QueryPanelChipBehavior`

The two things a chip row can mean. Standalone rather than nested in the generic panel so the
contract is assertable without naming three view types, and modelled as a value so one surface
cannot quietly become the other: a row where some chips filter and some navigate teaches a rule
and then breaks it.

## struct `QueryPanelChipLabel : View`

The label a header control wears, so a control added beside `Filter ›` matches it instead of
re-deriving 12 pt of padding and `chipHeight + 2` at a second call site.
