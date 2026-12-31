# `agent_connections.dart`

<small>`services/agent_connect/agent_connections.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/agent_connect/agent_connections.dart)</small>

## enum `ComputerAgent`

Agents that run on their own computer. They cannot approve Omi in the phone's browser, so each
gets its own MCP key, handed over through a one-time zkr link inside a copy-paste prompt.

## class `AgentConnections`

## class `AgentConnectService`

The calls the Connect an Agent screens make. Fields are seams for tests.

### `load()`

### `chatGptCanReadConversations()`

Whether ChatGPT can look up a conversation; grants only, for surfaces that do not show keys.

### `preparePrompt(ComputerAgent agent)`

Creates a key named for [agent], seals it in a one-time link, and returns the prompt that
carries the link. If the link cannot be made, the new key is deleted again. Older keys are left
alone here; [retireOlderKeys] replaces them once the new prompt has been handed over.

### `_deleteKey(created.id).catchError((_)`

### `retireOlderKeys(ComputerAgent agent, String keepKeyId)`

One live key per agent: revokes every key with [agent]'s name except [keepKeyId]. Called only
after the new prompt was copied, so an abandoned or failed attempt never cuts off a working
agent, and a list that missed a key (a failed reload) cannot leave a forgotten one behind.
Best effort: the next link for this agent retries.

## class `PreparedAgentPrompt`
