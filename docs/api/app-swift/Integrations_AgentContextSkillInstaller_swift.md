# `AgentContextSkillInstaller.swift`

<small>`Integrations/AgentContextSkillInstaller.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Integrations/AgentContextSkillInstaller.swift)</small>

## enum `AgentContextSkillInstaller`

Installs the small routing guide that teaches local coding agents when to use
the Omi MCP server they have just connected.

The hosted MCP server remains the data authority. This file contains no user
context or credential; it only points the agent at the tools exposed by that
server. Existing user-authored skills are preserved verbatim.

## enum `Outcome : Equatable`
