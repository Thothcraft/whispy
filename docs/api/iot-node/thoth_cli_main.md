# `thoth.cli.main`

<small>`thoth/cli/main.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/cli/main.py)</small>

``thoth`` CLI — controls the daemon via local IPC.

thoth daemon              run the node service in the foreground
thoth status              daemon + device status
thoth sensors             sensor inventory
thoth capture start|stop|list
thoth models              installed runtime models
thoth predict <label>     inject a prediction (drives actuators)
thoth pair                start device pairing with Brain
thoth doctor              diagnostics

## Functions

### `main(ctx, port)`

`@click.group()` `@click.option('--port', default=None, type=int, help='daemon local API port')` `@click.pass_context`

Thoth node CLI.

### `daemon(ctx, window, tick, stop, status_, dashboard, dashboard_port)`

`@main.command()` `@click.option('--window', default=2.0, type=float, help='window seconds')` `@click.option('--tick', default=2.0, type=float, help='loop rate Hz')` `@click.option('--stop', is_flag=True, help='stop the running daemon')` `@click.option('--status', 'status_', is_flag=True, help='show daemon state')` `@click.option('--dashboard/--no-dashboard', 'dashboard', default=None, help='serve the local dashboard UI (default: on, or the dashboard_enabled config key)')` `@click.option('--dashboard-port', 'dashboard_port', default=None, type=int, help='separate port for the dashboard UI (default: same as the API port 5000, or the dashboard_port config key)')` `@click.pass_context`

Run the node service in the foreground (single instance).

``thoth daemon --stop`` / ``--status`` control a running daemon via
its pidfile (~/.thoth/daemon.pid); a second start refuses while one
is already running.

### `status(ctx)`

`@main.command()` `@click.pass_context`

Show daemon + device status.

### `sensors(ctx)`

`@main.command()` `@click.pass_context`

List the node's sensor inventory.

### `actuators(ctx)`

`@main.command()` `@click.pass_context`

List the node's actuator inventory.

### `expose(ctx, lan, off, sensors_, actuators_, expose_port)`

`@main.command()` `@click.option('--lan', is_flag=True, help='bind the local API to the LAN')` `@click.option('--off', is_flag=True, help='return to loopback-only')` `@click.option('--sensor', 'sensors_', multiple=True, help='expose only these sensor ids (repeatable)')` `@click.option('--actuator', 'actuators_', multiple=True, help='expose only these actuator ids (repeatable)')` `@click.option('--port', 'expose_port', default=None, type=int)` `@click.pass_context`

Configure LAN exposure of this node's capabilities.

The daemon binds loopback by default; ``thoth expose --lan`` opts
into LAN access. ``--sensor``/``--actuator`` restrict which
capabilities are visible — permissions describe capabilities, not
HTTP routes. Restart the daemon to apply.

### `token(ctx)`

`@main.command()` `@click.pass_context`

Print the local API/dashboard token for this node.

### `capture()`

`@main.group()`

Manage captures.

### `capture_start(ctx, sensors)`

`@capture.command('start')` `@click.argument('sensors', nargs=-1)` `@click.pass_context`

Start a capture over the named sensors (or all).

### `capture_stop(ctx, capture_id)`

`@capture.command('stop')` `@click.argument('capture_id')` `@click.pass_context`

Stop a running capture.

### `capture_list(ctx)`

`@capture.command('list')` `@click.pass_context`

List captures.

### `models(ctx)`

`@main.command()` `@click.pass_context`

List installed runtime models.

### `predict(ctx, label, confidence)`

`@main.command()` `@click.argument('label')` `@click.option('--confidence', default=1.0, type=float)` `@click.pass_context`

Inject a prediction — drives linked actuators.

### `pair(ctx, user, password, brain)`

`@main.command()` `@click.option('--user', 'user', default=None, help='portal username/email (prompted when omitted)')` `@click.option('--password', default=None, help='portal password (prompted when omitted)')` `@click.option('--brain', 'brain', default=None, help='Brain base URL (default: configured or https://api.thothcraft.com)')` `@click.pass_context`

Pair this node with the portal (Brain) — full handshake.

Logs in as the portal user, starts device pairing, claims the code,
and writes the resulting device token into ~/.thoth/config.json.
A running daemon picks it up on its next heartbeat (~30 s); otherwise
restart with ``thoth daemon --stop`` + ``thoth daemon``.

### `context(ctx, remote)`

`@main.command()` `@click.option('--remote', is_flag=True, help='query Brain /v1/context instead of the local daemon')` `@click.pass_context`

Current context — local daemon or Brain context store.

### `uplink(ctx, rate_s, detail, enabled)`

`@main.command()` `@click.option('--rate', 'rate_s', type=float, default=None, help='seconds between context uplinks (5-3600)')` `@click.option('--detail', type=click.Choice(['minimal', 'descriptors', 'full']), default=None, help='how much descriptor detail to send')` `@click.option('--enable/--disable', 'enabled', default=None)` `@click.pass_context`

Show or set the context uplink (descriptors → Brain context map).

### `calibrate(ctx, name, auto_mode, reset, enabled)`

`@main.command()` `@click.argument('name', required=False)` `@click.option('--auto', 'auto_mode', is_flag=True, help='unlabeled 2-means calibration from recent history')` `@click.option('--reset', is_flag=True, help='drop the stored calibration')` `@click.option('--enable/--disable', 'enabled', default=None)` `@click.pass_context`

Calibrate built-in discriminators (guided by default).

No NAME lists discriminators. Guided mode prints each step, records
while you follow it, and advances when you press Enter.

### `events(ctx, brain, kind, since, device_id, follow)`

`@main.command()` `@click.option('--brain', is_flag=True, help='read the Brain event feed instead of local daemon state')` `@click.option('--kind', default=None, help='filter by event kind')` `@click.option('--since', default=None, help='event id or epoch ts — strict >')` `@click.option('--device', 'device_id', default=None)` `@click.option('--follow', is_flag=True, help='stream live events over SSE (no polling)')` `@click.pass_context`

Event feed — node events via Brain (or local status when offline).

### `sources()`

`@main.group()`

Observation sources — inventory and tails.

### `sources_list(ctx)`

`@sources.command('list')` `@click.pass_context`

Source descriptors (same surface as `thoth sensors`).

### `sources_tail(ctx, source_id, follow, cursor, interval)`

`@sources.command('tail')` `@click.argument('source_id')` `@click.option('--follow', is_flag=True, help='poll the cursor — streams new samples as they arrive')` `@click.option('--cursor', default=0, type=int, help='resume from this tail cursor')` `@click.option('--interval', default=1.0, type=float)` `@click.pass_context`

Tail one source's latest samples (raw, not the uplink path).

### `context_watch(ctx, interval)`

`@main.command('context-watch')` `@click.option('--interval', default=2.0, type=float)` `@click.pass_context`

Live context — re-render /api/v1/context states until Ctrl-C.

### `entities()`

`@main.group()`

Entity + relationship surface (persons, devices, spaces).

### `entities_list(ctx)`

`@entities.command('list')` `@click.pass_context`

### `entities_add(ctx, type_, name)`

`@entities.command('add')` `@click.argument('type_')` `@click.option('--name', default=None)` `@click.pass_context`

Create an entity: thoth entities add person --name alice

### `relationships(ctx, entity_id, rel)`

`@main.command()` `@click.option('--entity', 'entity_id', default=None)` `@click.option('--rel', default=None)` `@click.pass_context`

List edges — optionally filtered to one entity or rel type.

### `entities_relate(ctx, from_id, rel, to_id)`

`@entities.command('relate')` `@click.argument('from_id')` `@click.argument('rel')` `@click.argument('to_id')` `@click.pass_context`

thoth entities relate person:x wears device:y

### `mcp()`

`@main.command()`

Run the MCP stdio server (agents/IDEs <-> Thoth tools).

### `doctor(ctx)`

`@main.command()` `@click.pass_context`

Run node diagnostics.

## Internal functions

### `_pidfile()`

### `_read_pid() -> int | None`

### `_pid_alive(pid: int) -> bool`

### `_write_pid() -> None`

### `_clear_pid() -> None`

### `_client(ctx) -> DaemonClient`

### `_echo(data) -> None`

### `_brain_req(method: str, url: str, body = None, token = None, secret = None)`

Minimal JSON request — stdlib only, no new deps.
