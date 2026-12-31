# `AgentExtensionsSections.swift`

<small>`MainWindow/Pages/AgentExtensionsSections.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/AgentExtensionsSections.swift)</small>

## struct `McpServersSection : View`

User-added MCP servers from ~/.omi/mcp.json, listed on the Apps page next
to Imports/Exports.

## struct `SkillsSection : View`

User-authored skills (SKILL.md in ~/.omi/skills), listed on the Apps page.

## struct `ExtensionMarketplaceSection : View`

The "Marketplace" block both extension sections end with: browsable entries from a catalog,
in the same card grid as the installed ones above.

It renders nothing at all when the catalog is empty — an unreachable registry then costs the
user a section they were not using rather than an error over the servers they installed.

## struct `ExtensionLogo : View`

A publisher logo that degrades to a symbol.

`AsyncImage` is not usable here: many publishers serve SVG, which SwiftUI's image decoder
rejects while `NSImage` renders it, so half the marketplace showed a fallback symbol beside the
half that did not. Remote art is decoration either way — a slow, missing, or undecodable image
leaves the symbol rather than a hole where a card's identity should be.

## actor `ExtensionLogoLoader`

Session cache for catalog logo *bytes*. The same publisher icon appears on a card and again in
the detail sheet, and the grid re-renders on every keystroke of the search field.

Bytes rather than images: `NSImage` is not Sendable, so handing one out of an actor is a
strict-concurrency error, and a decoded image is not safe to share across isolation domains
anyway. Callers decode on their own actor.

### `data(for urlString: String)`

## struct `AgentExtensionEmptyCard : View`

## struct `AgentExtensionCard : View`

## struct `AddMcpServerSheet : View`

## struct `SkillEditorSheet : View`

Create or edit a skill: title plus SKILL.md content, with paste, file pick,
and drag-drop input. Saves straight to ~/.omi/skills/<slug>/SKILL.md.

## struct `LocalMcpDetailSheet : View`
