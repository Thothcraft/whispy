# `thoth.daemon.service`

<small>`thoth/daemon/service.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/daemon/service.py)</small>

ThothDaemon — the persistent node service.

Runs the Sensor→Model→Actuator loop on Whispy abstractions:

    sensors (whispy.local) → SampleStream (bounded, non-blocking)
        → WindowSynchronizer (missing/stale markers)
        → active processors → Prediction
        → action dispatcher → actuators (explicit ActionResult)

Also records captures, serves the authenticated local API, and reports
health. Sensor ingestion never blocks the loop (§55).

**`_OBS_BATCH_ACK_TIMEOUT_S`** = `90.0`


## class `ThothDaemon`

Persistent node service — owns the SMA loop and local API.

- **`_SENSOR_CFG_KEYS`** = `{'enabled', 'disabled'}`
- **`_SENSITIVE_MODALITIES`** = `{'camera', 'video'}`
- **`_SENSITIVE_ADAPTERS`** = `{'opencv-camera', 'camera', 'webcam'}`
- **`_AUTO_KINDS`** = `(('infinitime', 'watch'), ('pinetime', 'watch'), ('thothwatch', 'watch'), ('thoth watch', 'watch'), ('pinebuds', 'earbud`
- **`_BRAIN_NAME_KEYS`** = `('thothcraft-brain', 'thoth-brain', 'thothbrain')`
- **`SINK_PORT`** = `5003`
- **`_TASK_OBS_SCHEMAS`** = `{'presence': 'zone.presence.v1', 'zone': 'zone.zone.v1', 'activity': 'activity.har.v1'}`
- **`_RATE_WINDOW_S`** = `20.0`
- **`_CONF_CACHE_S`** = `30.0`

### `__init__(self, config: Optional[ConfigStore] = None, window_seconds: float = 2.0, tick_hz: float = 2.0, serve_ui: Optional[bool] = None, dashboard_port: Optional[int] = None)`

### `start(self) -> 'ThothDaemon'`

### `ensure_streams(self, sensor_ids = None) -> List[str]`

Open streams for a user-initiated consumer (capture,
calibration). The request itself IS the consent for deny-by-
default modalities like the camera — ``explicit=True`` grants
them; ``sensors.disabled`` still wins. Streams opened here are
tracked in ``_on_demand`` and closed once no active capture
references them. Returns the available stream ids.

### `start_live_stream(self, sensor_id: str) -> bool`

Open a stream for a user-selected live preview.

### `stop_live_stream(self, sensor_id: str) -> None`

Release a preview; active captures may still retain the stream.

### `build_calibration(self, label: str, capture_id: str) -> Optional[Dict[str, Any]]`

Per-sensor descriptor stats over a finished capture, saved
under ``~/.thoth/calibration/<label>.json`` and pushed to Brain
so context/chat agents get a measured baseline for the label.

### `wearable_links(self) -> List[Dict[str, Any]]`

Live central links to enrolled wearables (watch + earbuds).

### `wearable_session_state(self, device_id: str, state: str) -> Dict[str, Any]`

Voice-session feedback to a pair of enrolled earbuds.

### `net_status(self) -> Dict[str, Any]`

### `net_provision(self, ssid: str, psk: str = '', hidden: bool = False) -> Dict[str, Any]`

### `net_scan(self) -> List[Dict[str, Any]]`

### `net_disconnect(self) -> Dict[str, Any]`

### `drive_status(self) -> Dict[str, Any]`

### `drive_authorize(self, token_json: str) -> Dict[str, Any]`

### `drive_authorize_code(self, code: str) -> Dict[str, Any]`

### `drive_mount(self) -> Dict[str, Any]`

### `drive_unmount(self) -> Dict[str, Any]`

### `fs_list(self, path: str) -> Dict[str, Any]`

### `esp32_status(self) -> Dict[str, Any]`

Last-reported identity + Wi-Fi state per ESP32 board.

### `esp32_wifi_set(self, ssid: str = '', psk: str = '', use_host: bool = False) -> Dict[str, Any]`

Write ``wifi=<ssid>,<psk>`` to every ESP32 console port —
the board persists the creds, reboots and joins the AP. With
``use_host`` (or no explicit ssid) the host's own active Wi-Fi
credentials are used — "board joins whatever network the host
is on" is the default.

### `calibrate_zone(self, zone: str) -> Dict[str, Any]`

RSSI fingerprint calibration — fold the recent per-subject
RSSI samples into ``zone``'s per-anchor Gaussian distribution
(Phase 7 — recalibration merges, never replaces).

### `ble_enroll(self, address: str, kind: str = 'device', name: Optional[str] = None, person: Optional[str] = None) -> Dict[str, Any]`

Bind a BLE address to a stable ``device:<uuid>`` subject and
optionally a ``person:<uuid>`` via a ``wears`` edge.

### `ble_unenroll(self, address: str) -> Dict[str, Any]`

### `ble_known(self) -> Dict[str, Any]`

### `emit_event(self, kind: str, data: Dict[str, Any]) -> None`

Push a node→Brain frame (WS when connected, REST fallback).

### `emit_observation(self, obs: Observation | Dict[str, Any]) -> str`

Producer API: validate + enqueue one observation for uplink.

Sources call this for *context-relevant* envelopes only — raw
high-rate data stays on the capture/tail path. Returns the
observation_id (stable across reconnect redelivery).

### `shared_rooms(self) -> Dict[str, Any]`

Fetch the account's cached room layouts using this node token.

The Brain endpoint is read-only for device credentials and scopes
results to the account that owns this node.

### `stop(self) -> None`

### `sensor_exposed(self, sensor_id: str) -> bool`

### `actuator_exposed(self, actuator_id: str) -> bool`

### `tail_sensor(self, sensor_id: str, cursor: int = 0, limit: Optional[int] = None) -> Optional[Dict[str, Any]]`

Return buffered samples newer than ``cursor`` for one sensor.

Reads the stream's ring buffer non-destructively (``snapshot``), so
tailing never disturbs inference or captures. Each sample's own
``sequence`` is the ordering key, so a client's cursor is just the
last sequence it saw — stateless and safe for concurrent clients.
Returns ``None`` for unknown or non-exposed sensors.

``limit`` bounds the response: ``0`` returns only the latest cursor
(a cheap "jump to live edge" probe), and ``N`` returns the newest
``N`` samples — without it a fast sensor can dump the whole 4096-
sample ring on the first poll and stall the client.

### `actuators(self) -> List[Dict[str, Any]]`

Actuator inventory as descriptor dicts (exposure-filtered).

### `execute_actuator(self, actuator_id: str, command: Dict[str, Any]) -> Dict[str, Any]`

Execute an ActuatorCommand on a local actuator by id/kind.

Returns an ActionResult dict — explicit outcomes only (§7.6).

### `device_id(self) -> str`

`@property`

### `status(self) -> Dict[str, Any]`

### `recent_predictions(self, limit: int = 50) -> List[Dict[str, Any]]`

### `model_catalog(self) -> List[Dict[str, Any]]`

Runnable models: local whispy inventory + Brain's cloud catalog
when the node is paired. Cloud failures degrade to local-only.

### `compute(self) -> Dict[str, Any]`

Compute capability advertisement — probed, never fabricated.

Cached for 60s: probing spawns subprocesses (nvidia-smi) that can
be slow, and compute capability is semi-static.

### `health(self) -> Dict[str, Any]`

Structured health: per-source state, models, actuators, uptime.

### `capabilities(self) -> Dict[str, Any]`

Node capability advertisement (§12 /api/v1/capabilities).

Generic capability names — hardware appears as source types, not
product APIs. Probed, never fabricated: optional hardware that
isn't present simply doesn't appear.

### `sources(self) -> List[Dict[str, Any]]`

All observation-source descriptors (exposure-filtered).

### `source(self, key: str) -> Optional[Dict[str, Any]]`

### `source_conformance(self) -> Dict[str, Any]`

whispy conformance gate over every discovered sensor adapter.
Cached — these checks touch hardware and must not be cheap.

### `source_observations(self, source_id: str, cursor: int = 0) -> Optional[Dict[str, Any]]`

Canonical name for the sensor tail endpoint.

### `latest_observation(self, source_id: str) -> Optional[Dict[str, Any]]`

Just the newest sample — what live views actually want.

``tail`` over a whole buffer is for history; streaming UIs poll
``?latest=1`` and get one sample, so the response stays small
even when payloads are heavy (radar xy_map frames).

### `minutes(self) -> List[Dict[str, Any]]`

Minute summaries under the node's data root.

### `minute(self, minute_id: str) -> Optional[Dict[str, Any]]`

### `minute_second(self, minute_id: str, index: int) -> Optional[Dict[str, Any]]`

Second-level view of one minute (legacy chunk data normalized).

### `infer(self, request: Dict[str, Any]) -> Dict[str, Any]`

One-shot inference on the live window → canonical InferenceResult.

### `context(self) -> Dict[str, Any]`

Current device context — the same normalized shape Brain's
``/v1/context/state`` stores: latest prediction per model as a
state entry, plus room + metadata docs.

One context model backs every surface (local API, Brain
projection, SDK, MCP) — this method is the node-side view.

### `privacy(self) -> Dict[str, Any]`

Current exposure/privacy posture — what leaves this node.

### `sync_state(self) -> Dict[str, Any]`

Upload/sync posture for captures and minutes.

### `run_forever(self) -> None`

**Internal methods**

### `_adapter_configs(self) -> Dict[str, Dict[str, Any]]`

``sensors`` config → per-adapter options. Reserved keys
``enabled``/``disabled`` are the permission gates; every other
dict value is passed to the adapter of that name as its config.
The camera duty-cycles by default — its privacy LED is meant to
be ON as little as possible; ``idle_s: 0`` restores continuous
capture (needed by live video consumers).

### `_sensor_enabled(self, sensor, *, explicit: bool = False) -> bool`

Permission gate — whether this node may sample the sensor at
all (privacy: camera/mic exclusion happens BEFORE the device is
opened, not just hidden from the API). Config:
``sensors.enabled``  — allowlist (non-empty → only these),
``sensors.disabled`` — blocklist (always wins, even over an
explicit request); both match sensor id, modality
(camera/audio/radar/…) or adapter name.

### `_open_streams(self) -> None`

### `_push_calibration(self, doc: Dict[str, Any]) -> None`

Detached upload to Brain — best-effort, never stalls callers.

### `_auto_enroll_nearby(self) -> None`

Enroll devices advertising known thoth names so they onboard
like room1 does for the phone — powered on means connected.

### `_attach_watches(self) -> None`

Central-role links to enrolled wearables — subscribe to
motion, push context back. Retried from ``_tick`` while the
BLE loop isn't up yet (``attach()`` is a no-op once attached).

### `_start_api(self) -> None`

### `_start_mdns(self, port: int) -> None`

Advertise <device_name>.local + <hostname>.local over mDNS so
nodes on OSes without a responder (Windows) resolve .local too.
Only meaningful on a LAN-facing bind; loopback skips it.

### `_start_bluetooth(self) -> None`

BlueZ subsystem — observer/central roles feeding the
observation uplink; peripheral role is added by provisioning.

### `_ble_node_info(self) -> Dict[str, Any]`

BLE NODE_INFO characteristic — how to reach this node's API.

### `_link_compute_nodes(self) -> None`

### `_on_brain_state(self, addr: str, connected: bool) -> None`

### `_on_brain_status(self, addr: str, data: bytes) -> None`

Brain STATUS notify — 'online' means it joined the LAN; any
'failed:*' means the creds didn't work: re-push ours (the brain
stays linked waiting for exactly this).

### `_push_creds_to_brain(self, addr: str) -> None`

Forward room1's Wi-Fi creds to the brain's CONFIGURE char —
the same {ssid,psk} write the phone made to us. Extra ``node``
field tells the brain who its sense partner is.

### `_read_brain_node_info(self, addr: str) -> None`

Brain reports online — read its NODE_INFO for the API handoff
and record it as our compute node.

### `_start_provisioning(self) -> None`

Network bring-up: idle → provisioning → online/failed,
with the BLE commissioning GATT surface when unprovisioned.

### `_find_or_create_person(self, name: str) -> Dict[str, Any]`

### `_start_brain_ws(self) -> None`

Outbound Brain channel (CONTRACT §2) — only when paired.

### `_start_brain_ws_locked(self, token: str) -> None`

Launch the WS client; caller holds ``_ws_lock``.

### `_assistant_timeline(self, history_s: float) -> List[Dict[str, Any]]`

Recent events for the assistant's context window.

Prediction dicts (task/label/ts) plus the latest wearable
gestures, newest last, within ``history_s`` seconds.

### `_buds_feedback_for(self, device_id: str)`

Session-state writer for the earbuds link — prefers the named
link, falls back to the first connected PinebudsLink.

### `_node_event(self, kind: str, data: Dict[str, Any]) -> None`

Local event fanout (SSE) + Brain uplink.

### `_wearable_event(self, kind: str, data: Dict[str, Any]) -> None`

Wearable callback (PinebudsLink): gestures feed the voice
manager and the assistant timeline before going out.

### `_emit_state(self, state: Dict[str, Any]) -> None`

One estimator state transition → context.state.v1 on the
uplink (evidence-linked) and the local event fanout.

### `_flush_observations(self) -> None`

Drain the spool into ``observation_batch`` WS frames.

Peek-then-ack: items leave the spool only after Brain confirms
it *committed* the batch (``observation_ack`` →
``_observation_batch_sent``); a failed frame or a lost ack keeps
items pending so they are re-sent — Brain dedupes on
observation_id (contract §2).

### `_observation_batch_sent(self, batch_id: str) -> None`

Brain persistence ack → clear items out of the spool.

### `_observation_batch_failed(self, batch_id: str) -> None`

Send died — drop the inflight marker; items stay pending and
are re-sent on the next flush.

### `_automation_fired(self, auto: Any, action_cfg: Dict[str, Any], prediction: Any) -> None`

AutomationManager → CONTRACT §6 trigger_fired event.

### `_room_changed(self, doc: Dict[str, Any]) -> None`

Room PUT → broadcast room_changed + authoritative REST sync
(CONTRACT §1.2 — node POSTs the doc to Brain on every change).

### `_maybe_refresh_metadata(self, force: bool = False, inline: bool = False) -> None`

Refresh inferred metadata (≥60 s cadence) off the SMA thread.

``public_geo`` does a network call — run it on a helper thread so
an unreachable egress never stalls inference. ``inline`` is the
synchronous path used by tests.

### `_loop(self) -> None`

### `_tick(self) -> None`

### `_run_discriminators(self, window: Any) -> List[Any]`

Built-in discriminators: record calibration windows, predict
when calibrated, and publish like any model prediction.

### `_run_task_models(self, window: Any) -> None`

Task-model hub (D-10): presence/zone predictions, edge-emitted
as observations + prediction events like the model registry.

### `_task_model_observation(self, item: Dict[str, Any]) -> None`

Feed IMU windows into the activity/posture models.

### `_maybe_context_uplink(self, window: Any) -> None`

### `_emit_prediction_edge(self, model: Any, prediction: Any) -> None`

Emit a ``prediction`` event on each label transition.

Brain projects these into ContextState (``key=prediction``) →
ContextEvent → server-side rules. Edge-triggered so a steady
label never floods the channel.

### `_execute_action(self, key: str, action: Any, pred: Any) -> None`

Dispatcher executor — runs the actuator, then bridges
``notification`` results onto the node→Brain event channel so a
triggered rule surfaces as a push notification on the app.

### `_fire_actions(self, model: Any, prediction: Any) -> None`

### `_maybe_heartbeat(self) -> None`

POST /api/device/heartbeat so the portal sees this node online.

Runs at most every ``heartbeat_interval_s`` (default 30s — Brain's
online timeout is 90s). No-op until a device token is configured.
Reloads config each tick so ``thoth pair`` on a running daemon
takes effect without a restart; the WS tunnel is (re)started the
first time a token appears.
Failures are logged at debug level: an unreachable Brain must never
disturb local sensing.

### `_heartbeat_inventory(self) -> Dict[str, Any]`

Sensor/actuator inventory + LAN endpoint for the registry.

Brain stores this under ``device.hardware_info``: ``local_api``
lets same-LAN clients (and Brain-side actuation) reach the node;
``sensors`` feeds ``/v1/devices/{id}/sensors``.

### `_activity(self) -> Dict[str, Any]`

Live "what is this node doing" snapshot for the fleet UI.

Lands under ``device.hardware_info.activity`` via the heartbeat
merge — mode + the sensors/captures/models/watch links actually
live right now, so the app can answer "idle? collecting through
the dashboard? streaming which sensors?" without guessing.

### `_record_captures(self) -> None`

Flush each capture's private subscription queue to disk.

Subscriptions are non-destructive: recording never removes samples
from the shared buffer the synchronizer reads, and concurrent
captures each receive their own copy of every sample.

### `_exposure(self) -> Dict[str, Any]`

Capability exposure lists set by ``thoth expose``.

``{"sensors": [...], "actuators": [...]}`` — empty/absent lists
mean "all". Permissions describe capabilities, not HTTP routes.

### `_measured_rate(self, stream: Any) -> Optional[float]`

Observed sample rate (Hz) over the last _RATE_WINDOW_S of the
ring buffer — the 'actual' half of device inspection (G11).

### `_annotate_rate(self, desc: Dict[str, Any], sensor: Any = None) -> Dict[str, Any]`

Attach expected_rate (declared sample_rate) + actual_rate
(measured) to a source descriptor dict.

### `_detect_domains(self) -> Dict[str, bool]`

Canonical sensing domains probed from descriptors, adapters
and subsystems — honest presence bits for the capabilities ad.

### `_minutes_root(self)`

## Internal functions

### `_probe_bluetooth() -> bool`

Cheap BlueZ presence probe for the capabilities advertisement —
no daemon ownership; the BLE subsystem owns the controller.

### `_lan_ip() -> Optional[str]`

Best-effort primary LAN IPv4 (UDP connect — no traffic is sent).

### `_compute_link_path()`

### `_compute_link_load()`

### `_compute_link_save(state: dict) -> None`
