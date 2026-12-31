# `McpServerProbe.swift`

<small>`Chat/McpServerProbe.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/McpServerProbe.swift)</small>

## enum `McpServerProbe`

Whether a configured MCP server actually answers, and with what.

Without this every server read "Active in chat" — including one whose command is not installed,
whose token expired, or whose URL moved. The user found out in a conversation, where the only
symptom is the assistant quietly not having the tools it should.

The probe speaks the same three messages the runtime does (`initialize`, `notifications/
initialized`, `tools/list`) so a server that passes here is one the runtime can use.

## enum `Status : Equatable`

## enum `Target : Sendable, Equatable`

A server's config reduced to what a probe needs, and to values that can cross an actor
boundary — the raw `[String: Any]` entry cannot.
