# `ProductKnowledgeBase.swift`

<small>`Chat/ProductKnowledgeBase.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ProductKnowledgeBase.swift)</small>

## struct `ProductKnowledgeDocument : Equatable, Sendable`

One shipped product-knowledge article. `sources` names the code the facts
were checked against; the tool result omits those paths.

## struct `ProductKnowledgeLibrary : Equatable, Sendable`

The product guide bundled with this build of the app.

### `answer(query rawQuery: String?, topic rawTopic: String?)`

### `add(_ url: URL)`

## enum `ProductKnowledgeTool`

Local read of the shipped product guide. No network, and no invented text
when the bundle is missing.
