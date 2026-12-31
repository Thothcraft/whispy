# `TaskAgentSettings.swift`

<small>`ProactiveAssistants/Assistants/TaskAgent/TaskAgentSettings.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskAgent/TaskAgentSettings.swift)</small>

## class `TaskAgentSettings : ObservableObject, @unchecked Sendable`

Settings for the task chat thread.

The terminal task agent (tmux + CLI) and every "execute this task" affordance
were removed: tasks are a list the user keeps, not an agent surface. What
remains is the workstream-backed chat thread and the prompt that opens it.

### `buildCanonicalTaskPrompt(for task: TaskActionItem)`

Build the bounded canonical prompt for the workstream-backed thread.
Runtime history and prior output come from the kernel/context packet,
never from the legacy tmux projection.
