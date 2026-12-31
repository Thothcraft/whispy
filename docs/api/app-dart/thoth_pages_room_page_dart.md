# `room_page.dart`

<small>`thoth/pages/room_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/pages/room_page.dart)</small>

## class `RoomPage extends StatefulWidget`

## class `_RoomPageState extends State<RoomPage>`

### `initState()`

### `deactivate()`

### `build(BuildContext context)`

## class `_RoomSetup extends StatefulWidget`

## class `_RoomSetupState extends State<_RoomSetup>`

BLE-first setup — the same "power on → it shows up → tap to connect"
flow the other devices use. The node advertises `room*`; tapping it
connects over GATT, reads where its API is (or provisions Wi-Fi first),
and links the Brain session — no address or password entry.

### `initState()`

### `_run(Future<void> Function() fn)`

### `setState(()`

### `build(BuildContext context)`

## class `_BleOnboard extends StatefulWidget`

The BLE onboarding surface: scan state, discovered nodes, and — when a
node isn't on Wi-Fi yet — the credential picker that provisions it.

## class `_BleOnboardState extends State<_BleOnboard>`

### `initState()`

### `_prefillPhoneWifi()`

### `build(BuildContext context)`

## class `_StageCard extends StatelessWidget`

### `build(BuildContext context)`

## class `_ProvisionStatus extends StatelessWidget`

### `build(BuildContext context)`

## class `_ScanResults extends StatelessWidget`

### `build(BuildContext context)`

## class `_ProvisionForm extends StatelessWidget`

### `build(BuildContext context)`

## class `_StatusCard extends StatelessWidget`

### `build(BuildContext context)`

## class `_ReconnectCard extends StatelessWidget`

Shown when the saved host is dead — a changed LAN IP is re-resolved by
the provider's fallback chain; if the node moved networks the user
re-onboards over BLE from here.

### `build(BuildContext context)`

## class `_LiveRow extends StatelessWidget`

### `build(BuildContext context)`

## class `_AiCard extends StatelessWidget`

STT/TTS/LLM run on the Edge Brain — the room node carries no inference
daemons — so this card probes the brain's AI routes and reports which are
served, rather than showing the node's (always empty) status table.

### `_probe()`

A route answers 'served' on any response that isn't a 404 — an
auth/method rejection (401/405/422) still proves the endpoint exists.

### `build(BuildContext context)`

### `row(String name, String label)`

## class `_ModelsCard extends StatelessWidget`

### `build(BuildContext context)`

## class `_CalibrationCard extends StatelessWidget`

### `build(BuildContext context)`

## class `_TasksCard extends StatelessWidget`

### `_createTask(BuildContext context)`

### `build(BuildContext context)`
