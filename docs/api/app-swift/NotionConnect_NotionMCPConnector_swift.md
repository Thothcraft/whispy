# `NotionMCPConnector.swift`

<small>`NotionConnect/NotionMCPConnector.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/NotionConnect/NotionMCPConnector.swift)</small>

## class `NotionMCPConnector : @unchecked Sendable`

Connects Omi to the user's Notion workspace over Notion's hosted MCP server
(mcp.notion.com). One OAuth grant powers both directions: writing the
"Omi Memories" page today, and reading workspace content into Omi later
(the token also covers notion-search / notion-fetch).

Auth is standard MCP OAuth: dynamic client registration + PKCE + loopback
redirect. No pre-registered client and no Notion app review is needed —
the /register endpoint is open (verified live 2026-07-21).

### `disconnect()`

### `connect()`

Full browser OAuth: register a client for a fresh loopback port, open the
consent page, await the redirect, exchange the code, store tokens.

### `syncMemories(markdown: String)`

Writes the markdown pack to the "Omi Memories" page: replaces content when
the page exists, creates it (and remembers its id) on first sync or if the
user deleted it.

## struct `StoredAuth : Codable`

## enum `ConnectError : LocalizedError`

## extension `Data`

## Functions

### `cancel()`

### `waitForCallback(timeout: TimeInterval)`
