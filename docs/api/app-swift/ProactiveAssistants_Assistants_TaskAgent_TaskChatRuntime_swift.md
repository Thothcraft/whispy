# `TaskChatRuntime.swift`

<small>`ProactiveAssistants/Assistants/TaskAgent/TaskChatRuntime.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskAgent/TaskChatRuntime.swift)</small>

## extension `AgentBridge : @preconcurrency TaskChatRuntimeControlBridge`

## struct `TaskToolInputBox : @unchecked Sendable`

`@unchecked Sendable` carrier for the non-Sendable `[String: Any]` tool
payloads that must cross from `@MainActor` `TaskChatRuntime` into the
`AgentBridge` actor. The box is unwrapped inside the actor (same isolation),
so the dictionary never actually races across a boundary.

## extension `AgentBridge`

## enum `TaskChatRuntime`

## struct `QueryRouting : Equatable, Sendable`
