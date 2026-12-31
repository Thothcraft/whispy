# `utils.conversations.overview_markdown`

<small>`utils/conversations/overview_markdown.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/overview_markdown.py)</small>

Safe HTML for notes-v2 overview markdown in share emails.

Notes v2 stores ``conversation.structured.overview`` as markdown. The share
email used to escape each line as plain text, so every external recipient saw
literal ``##`` and ``-``. This module renders a closed subset — headings,
paragraphs, bullet and numbered lists, bold, italic, and ``http(s)`` links —
without a third-party parser. Every text node is escaped first, so HTML from
the model never reaches the email.

**`_HEADING`** = `re.compile('^(#{1,6})\\s+(.+?)\\s*$')`

**`_UL_ITEM`** = `re.compile('^[-*+]\\s+(.+)$')`

**`_OL_ITEM`** = `re.compile('^\\d+\\.\\s+(.+)$')`

**`_LINK`** = `re.compile('\\[([^\\]]+)\\]\\((https?://[^)\\s]+)\\)')`

**`_BOLD`** = `re.compile('\\*\\*(.+?)\\*\\*')`

**`_ITALIC`** = `re.compile('(?<!\\*)\\*(?!\\*)(.+?)(?<!\\*)\\*(?!\\*)')`


## Functions

### `overview_to_email_html(overview: str) -> str`

Render overview markdown to a safe HTML fragment for the share email.

## Internal functions

### `_escape_text(value: str) -> str`

### `_inline(text: str) -> str`

### `_is_special(line: str) -> bool`
