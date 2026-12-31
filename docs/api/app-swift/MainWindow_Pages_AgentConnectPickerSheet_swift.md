# `AgentConnectPickerSheet.swift`

<small>`MainWindow/Pages/AgentConnectPickerSheet.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/AgentConnectPickerSheet.swift)</small>

## struct `ConnectDestinationSheet : View`

Connect sheet for a grouped agent (Claude → Claude Code + Cloud, ChatGPT →
Codex + directory app). Both options are shown on screen at once as cards — no
picker — each with a prominent primary action and a quiet manual fallback.
The ChatGPT directory option is listed first so the one-click path leads.

## struct `ClaudeCodeRestartSubtitle : View`

Setup-complete subtitle for Claude Code. Detects running CLI sessions: none →
"you're all set"; some → the restart note plus an explicit button that stops
them (SIGTERM; `claude --continue` resumes). Shared by ConnectOptionCard and
MemoryExportDestinationSheet.

## struct `DeveloperHomeLink : View`

Quiet door from a connect sheet to the web developer home, for agents without a one-click path
here or for anyone who wants a copy-paste setup prompt or their own key.
