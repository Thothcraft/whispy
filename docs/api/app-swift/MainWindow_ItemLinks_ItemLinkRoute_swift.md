# `ItemLinkRoute.swift`

<small>`MainWindow/ItemLinks/ItemLinkRoute.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ItemLinks/ItemLinkRoute.swift)</small>

## enum `ItemLinkKind : String, CaseIterable, Sendable`

The kinds of record an item link can name. The raw values are the wire
keys of the shared item-list link contract (`/items?conversation=…&task=…`)
and the host of the singular `<scheme>://<kind>/<id>` links.

## struct `ItemLinkReference : Hashable, Sendable`

One record named by a link. Carries only the kind and id: the contract
puts no titles or other content in the URL.

## enum `ItemLinkRoute : Equatable, Sendable`

What an incoming app-scheme URL asks the main window to show.

## enum `ItemLinkParser`

Parses the app-scheme item links. Pure so the URL contract is tested
without AppKit, the network, or the auth callback.

The scheme is not checked here: macOS only delivers URLs for the schemes
this bundle registered (`omi-computer`, `omi-computer-dev`, or a named
bundle's `omi-<slug>`), and the auth callback shares the same scheme.
