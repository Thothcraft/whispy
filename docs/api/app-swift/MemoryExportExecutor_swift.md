# `MemoryExportExecutor.swift`

<small>`MemoryExportExecutor.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MemoryExportExecutor.swift)</small>

## enum `MemoryExportExecutor`

## enum `Mode : Sendable`

## struct `Outcome : Sendable`

## enum `ExecutorError : LocalizedError`

## enum `ClaudeCodeSessions`

Detects running Claude Code CLI sessions so the post-setup UI can offer to
stop them (new MCP config only loads at session start). Stopping is safe-ish:
Claude Code persists conversations, so `claude --continue` resumes them.
