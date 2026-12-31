# `utils.retrieval.tools.web_tools`

<small>`utils/retrieval/tools/web_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/web_tools.py)</small>

Tools for fetching content from specific URLs.

**`_SKIP_TAGS`** = `{'script', 'style', 'noscript', 'head', 'meta', 'link', 'svg', 'iframe', 'nav', 'footer'}`

**`_BLOCK_TAGS`** = `{'p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'br', 'tr', 'blockquote', 'section', 'article'}`

**`_MAX_CONTENT_CHARS`** = `8000`

**`_MAX_BODY_BYTES`** = `512 * 1024`

**`_MAX_REDIRECTS`** = `5`

**`_PRIVATE_NETWORKS`** = `[ipaddress.ip_network('127.0.0.0/8'), ipaddress.ip_network('10.0.0.0/8'), ipaddress.ip_network('172.16.0.0/12'), ipaddre`

**`_PARSEABLE_TYPES`** = `('text/html', 'text/plain', 'application/xhtml+xml', 'application/xml')`

**`_JSON_LD_FIELDS`** = `[('name', 'Title'), ('headline', 'Headline'), ('uploadDate', 'Upload date'), ('datePublished', 'Published'), ('dateModif`


## class `_TextExtractor(HTMLParser)` *(internal)*

### `__init__(self) -> None`

### `handle_starttag(self, tag: str, attrs: Any) -> None`

### `handle_endtag(self, tag: str) -> None`

### `handle_data(self, data: str) -> None`

## Functions

### `async fetch_url_tool(url: str) -> str`

`@tool`

Fetch and read the content of a specific web page URL.

Use this tool when:
- The user shares a direct URL and asks you to read, summarize, or analyze it
- The user says "check this link", "what does this page say", "summarize this article" with a URL
- You need to read the actual content at a specific web address

DO NOT use this tool for general web searches — use web_search instead.

Args:
    url: The full URL to fetch (must start with http:// or https://)

Returns:
    The readable text content of the page (up to 8000 characters)

## Internal functions

### `_format_web_page_content(url: str, text: str) -> str`

Keep page text visibly quoted and report any content cap.

### `_extract_meta_tags(html: str) -> str`

Extract page title, meta description, and Open Graph tags.
These are set even on fully JS-rendered pages (needed for SEO/social sharing)
and live inside <head>, which the HTML stripper skips entirely.

### `_extract_json_ld(html: str) -> str`

Pull text from <script type="application/ld+json"> blocks.
Many JS-rendered pages (YouTube, articles) embed their canonical metadata
here even when the visible DOM is empty without JS execution.
Returns a formatted multi-line string, or '' if nothing useful is found.

### `_is_private_ip(ip_str: str) -> bool`

### `async _hostname_is_public(hostname: str) -> bool`

Resolve hostname and return True only if every IP is a public address.

### `_html_to_text(html: str) -> str`

### `async _fetch_page(url: str, headers: Dict[str, str]) -> Tuple[int, str, str]`

Fetch *url* with SSRF guard, manual redirect following, and a body-size cap.
Returns (status_code, content_type, body_text).
Raises ValueError on SSRF/redirect violations.
