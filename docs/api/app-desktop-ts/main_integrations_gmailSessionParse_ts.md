# `gmailSessionParse.ts`

<small>`main/integrations/gmailSessionParse.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/integrations/gmailSessionParse.ts)</small>

## interface `GmailParseResult`

## Functions

### `sha1Hex(input: string)`

### `isoFromMillis(ms: number | null | undefined)`

### `xmlDecode(value: string)`

Minimal XML entity decode (ElementTree decodes these automatically). `&amp;` last.

### `codePoint(n: number)`

### `firstTagText(block: string, tag: string)`

Text of the first `<tag ...>text</tag>` inside a block (namespace-agnostic, unprefixed).
