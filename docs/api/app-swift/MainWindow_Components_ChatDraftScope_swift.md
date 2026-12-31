# `ChatDraftScope.swift`

<small>`MainWindow/Components/ChatDraftScope.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatDraftScope.swift)</small>

## struct `ChatDraftScope <Content: View>: View`

Subscribes to the composer draft on behalf of exactly the subtree that has
to redraw while the reader types, and hands that subtree a binding.

The composer text is not published on `ChatProvider` (see
`ChatComposerDraft`), so a page observing the provider is no longer woken by
typing. Any view whose appearance genuinely depends on the live text — the
input field itself, and Home's ask bar whose width tracks the typed string —
wraps itself in this scope instead, which keeps the per-keystroke
invalidation inside the composer.
