# `add_mcp_server_page.dart`

<small>`pages/apps/add_mcp_server_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/add_mcp_server_page.dart)</small>

## class `AddMcpServerPage extends StatefulWidget`

## class `_AddMcpServerPageState extends State<AddMcpServerPage> with WidgetsBindingObserver`

### `initState()`

### `_serverChanged()`

A registration and its authorization belong to the URL they were made for.
Editing the URL away from the attempt's URL retires the whole attempt: its
pending registration, browser launch, detail read and wait. The registration
stays keyed to its own URL, so only an explicit Connect on that exact URL reuses it.

### `_retireAttempt()`

### `setState(()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `dispose()`

### `_connect()`

### `_startPollingForCompletion(_ConnectAttempt attempt, String id)`

### `unawaited(wait.start().then((outcome)`

### `_navigateToAppDetail(String id, _ConnectAttempt attempt)`

### `_showError(String message)`

### `build(BuildContext context)`

## class `_Registration`

A server registration, fixed to the account and URL it was made for.

## class `_ConnectAttempt`

One Connect press: the URL and account it was made for, and its place in order.
