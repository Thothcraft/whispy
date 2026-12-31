# `SummaryDocumentProse.swift`

<small>`MainWindow/Components/SummaryDocumentProse.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/SummaryDocumentProse.swift)</small>

## enum `SummaryDocumentProse`

Block semantics for settled documents, rendered in the existing selectable NSTextView.
Chat retains its whitespace-preserving streaming parser. Tables and fenced code stay with
OmiMarkdown's block renderers; this handles their surrounding prose without SelectionOverlay.
