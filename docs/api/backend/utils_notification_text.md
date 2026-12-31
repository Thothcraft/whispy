# `utils.notification_text`

<small>`utils/notification_text.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/notification_text.py)</small>

Plain-text rendering for push notification bodies.

Notification bodies are rendered by the OS, which has no markdown support: an
answer written as ``**US President**: ...`` shows the literal asterisks on the
lock screen. The markdown stays in the message payload (the app renders it in
chat) — only the displayed body is flattened.

**`_FENCE_RE`** = `re.compile('^\\s*`{3,}[^`\\n]*$', re.MULTILINE)`

**`_IMAGE_RE`** = `re.compile('!\\[([^\\]]*)\\]\\((?:[^()\\s]|\\([^()]*\\))*(?:\\s+(?:"[^"]*"|\\\'[^\\\']*\\\'|\\([^()]*\\)))?\\)')`

**`_LINK_RE`** = `re.compile('\\[([^\\]]*)\\]\\((?:[^()\\s]|\\([^()]*\\))*(?:\\s+(?:"[^"]*"|\\\'[^\\\']*\\\'|\\([^()]*\\)))?\\)')`

**`_HEADING_RE`** = `re.compile('^\\s{0,3}#{1,6}\\s+', re.MULTILINE)`

**`_BLOCKQUOTE_RE`** = `re.compile('^\\s{0,3}>\\s?', re.MULTILINE)`

**`_HORIZONTAL_RULE_RE`** = `re.compile('^\\s{0,3}([-*_])\\s*(?:\\1\\s*){2,}$', re.MULTILINE)`

**`_BULLET_RE`** = `re.compile('^(\\s*)[-*+]\\s+', re.MULTILINE)`

**`_INLINE_CODE_RE`** = `re.compile('`+([^`]+)`+')`

**`_BOLD_ITALIC_RE`** = `re.compile('(\\*{1,3})(\\S.*?\\S|\\S)\\1', re.DOTALL)`

**`_UNDERSCORE_EMPHASIS_RE`** = `re.compile('(?<![\\w\\\\])(_{1,3})(\\S.*?\\S|\\S)\\1(?![\\w])', re.DOTALL)`

**`_STRIKETHROUGH_RE`** = `re.compile('~~(\\S.*?\\S|\\S)~~', re.DOTALL)`

**`_BLANK_LINES_RE`** = `re.compile('\\n{3,}')`


## Functions

### `to_plain_text(body: str) -> str`

Flatten markdown in ``body`` to what the OS should display.
