# `utils.messaging.adapters.rendering`

<small>`utils/messaging/adapters/rendering.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/adapters/rendering.py)</small>

Standard Markdown rendered by the adapter, with content-free item URLs.

**`_CITATION_LIST`** = `'#?\\s*+\\d++(?:\\s*+[,;–-]\\s*+#?\\s*+\\d++)*+'`

**`CITATION_PATTERN`** = `f'(?:\\[\\s*+{_CITATION_LIST}\\s*+\\](?!\\()|【\\s*+{_CITATION_LIST}\\s*+】|\\[\\^\\s*+{_CITATION_LIST}\\s*+\\])'`

**`CITATIONS`** = `re.compile(CITATION_PATTERN)`

**`_CITATIONS_WITH_SPACE`** = `re.compile('[ \\t\\u00a0]*+(?:' + CITATION_PATTERN + ')')`

**`_MARKDOWN_LINK`** = `re.compile('\\[([^\\]\\n]*)\\]\\(([^)\\n]*)\\)')`

**`_UNSAFE_SCHEME`** = `re.compile('(?i)(?:javascript|data|vbscript|file)\\s*:[^\\s<>()]*|\\bhttp(?!s)\\s*:[^\\s<>()]*')`

**`_BUTTON_LABEL_LIMIT`** = `30`


## class `_HTMLUnits(HTMLParser)` *(internal)*

### `__init__(self)`

### `handle_starttag(self, tag, attrs)`

### `handle_endtag(self, tag)`

### `handle_data(self, data)`

### `handle_entityref(self, name)`

### `handle_charref(self, name)`

## Functions

### `item_link(kind, item_id)`

### `item_list_link(items)`

Content-free ordered navigation; encode IDs without changing repeated keys.

### `valid_item_link(url)`

Accept only canonical singular/list links on the configured share base.

### `strip_citations(text)`

### `source_phrases(text, sources = ())`

### `linked_items(response)`

### `button_label(title)`

Keep complete words within a phone-sized row, including the ellipsis.

### `item_buttons(items)`

### `render_markdown(text, *, rich)`

### `plain(text)`

### `split_text(text, size)`

Split in UTF-16 units without splitting astral code points.

### `split_html(text, size)`

Close/reopen the active stack at boundaries; tags and entities are atomic.

Budget includes markup, conservatively below Telegram's parsed-text limit.

### `telegram(text, size = 4096)`

### `html_plain(text)`

Provider rejected known HTML; strip markup and decode only entities.

## Internal functions

### `_https_url(url)`

https URLs with a host only. javascript:, http, and scheme-relative links are not links.

### `_drop_unsafe_links(text)`

### `_spoiler(state, silent)`

### `_tokens(text)`

### `_inline(tokens, rich)`

### `_render_table(tokens, rich)`
