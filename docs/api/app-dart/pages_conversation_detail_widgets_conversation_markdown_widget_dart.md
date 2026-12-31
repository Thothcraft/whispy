# `conversation_markdown_widget.dart`

<small>`pages/conversation_detail/widgets/conversation_markdown_widget.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/conversation_markdown_widget.dart)</small>

## class `ConversationMarkdownWidget extends StatefulWidget`

## class `_ConversationMarkdownWidgetState extends State<ConversationMarkdownWidget>`

### `initState()`

### `didUpdateWidget(ConversationMarkdownWidget oldWidget)`

### `dispose()`

### `_initializeParagraphs()`

### `_findParagraphForSearchResult()`

### `_getLocalSearchIndex(int paragraphIndex)`

### `_scrollToSearchResult()`

### `build(BuildContext context)`

### `_resetGlobalCounter()`

### `_highlightSearchInMarkdown(String content, String searchQuery, int currentResultIndex)`

## class `ConversationMarkdownSliver extends StatefulWidget`

A sliver-backed Markdown renderer for the conversation summary.

[MarkdownBody] eagerly lays out every parsed block when it is placed inside
the summary's shrink-wrapped scroll view. The normal path uses the
flutter_markdown AST widgets directly in a [SliverList], so only blocks in
or near the viewport participate in layout and paint. Search keeps the
paragraph-level structure used by the existing highlight/scroll behavior.

## class `_ConversationMarkdownSliverState extends State<ConversationMarkdownSliver>`

### `initState()`

### `didUpdateWidget(ConversationMarkdownSliver oldWidget)`

### `_initializeParagraphs()`

### `build(BuildContext context)`

### `_getLocalSearchIndex(int paragraphIndex)`

### `_countMatches(String text, String query)`

### `_scrollToSearchResult()`

### `_findParagraphForSearchResult()`

### `_highlightSearchInMarkdown(String content, String searchQuery, int currentResultIndex)`

## class `_LazyConversationMarkdown extends Markdown`

### `build(BuildContext context, List<Widget>? children)`

## class `_SearchHighlightSyntax extends md.InlineSyntax`

### `onMatch(md.InlineParser parser, Match match)`

## class `_SearchHighlightBuilder extends MarkdownElementBuilder`

### `visitElementAfter(md.Element element, TextStyle? preferredStyle)`

## Functions

### `_conversationMarkdownStyle(BuildContext context)`

Omi v8 `.sum`: 17/600 section headings in the primary ink over 17 pt words at a 1.5 line in 80 %
ink, bullets 20 pt in.
