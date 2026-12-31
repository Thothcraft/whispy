# `connect_agent_page.dart`

<small>`pages/settings/connect_agent/connect_agent_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/connect_agent/connect_agent_page.dart)</small>

## class `ConnectAgentPage extends StatefulWidget`

Connect an Agent: ChatGPT in one tap, and agents with their own computer through a copy-paste
prompt that carries a one-time key link. Reloads when the app returns to the foreground, so a
ChatGPT approval made in the ChatGPT app shows up on return.

## class `_ConnectAgentPageState extends State<ConnectAgentPage> with WidgetsBindingObserver`

### `initState()`

### `dispose()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_load()`

Reloads from the server. A failed reload after the first load keeps the list but says so,
so a stale row is never shown as current without a word.

### `setState(()`

### `_openChatGpt()`

### `_openAgent(ComputerAgent agent)`

### `build(BuildContext context)`

### `_agentRow(BuildContext context, ComputerAgent agent, AgentConnections connections)`
