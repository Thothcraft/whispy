# `thoth.bluetooth.subsystem`

<small>`thoth/bluetooth/subsystem.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/bluetooth/subsystem.py)</small>

Bluetooth subsystem — the node's BLE observer / central / peripheral
roles on BlueZ, feeding the observation/v1 uplink.

Roles (CONTRACT §0): *observer* duty-cycles advertisement scanning and
emits ``ble.rssi.v1`` / ``ble.presence.v1``; *central* keeps managed
connections to enrolled peripherals (provisioning, wearable IMU) with
backoff; *peripheral* hosts the commissioning GATT service (Phase 3).

Privacy (contract §1): raw MACs never leave the node. Unknown
advertisers get a node-scoped anonymous subject
(``device:ble:<hmac12>``); enrolled devices get their stable
``device:<uuid>`` from :class:`KnownDeviceStore`.

## class `_CentralSession` *(internal)*

State for one managed central-role connection.

### `__init__(self, address: str, addr_hash: str, subscriptions: Dict[str, Callable[[bytes], None]], on_state: Optional[Callable[[str, bool], None]])`

## class `BluetoothSubsystem`

Owns the controller, the scan duty cycle, and BLE identity.

``config`` is a :class:`~thoth.settings.ConfigStore`-like mapping;
``emit`` is ``ThothDaemon.emit_observation`` (thread-safe). ``backend``
is injectable — tests drive a fake; production uses
:func:`~thoth.bluetooth.backend.default_backend`.

- **`_prov_handlers`** = `Dict[str, Optional[Callable]]`
- **`_peripheral_up`** = `False`
- **`_gatt_app`** = `None`

### `__init__(self, config: Any, emit: Callable[[Observation], Any], device_id: str, *, backend: Any = None, adapter: Optional[str] = None, known: Optional[KnownDeviceStore] = None)`

### `enabled(self) -> bool`

`@property`

### `addr_hash(address: str, salt: bytes) -> str`

`@staticmethod`

Node-scoped anonymous id — unlinkable off-node, stable on-node.

### `start(self) -> 'BluetoothSubsystem'`

### `stop(self) -> None`

### `set_peripheral_handlers(self, *, on_configure = None, on_scan = None, get_status = None, node_info = None) -> None`

Install callbacks the GATT commissioning service invokes.

``on_configure(payload)`` — Wi-Fi credentials write; ``on_scan()`` —
visible networks; ``get_status()`` — provisioning state JSON;
``node_info()`` — {device_id, name, hostname, ip, port} for the
app's post-BLE HTTP handoff.

### `notify_peripheral_status(self) -> None`

Push a status notification to any connected BLE central.

### `central_connect(self, address: str, subscriptions: Optional[Dict[str, Callable]] = None, on_state: Optional[Callable[[str, bool], None]] = None) -> bool`

Open a managed central-role link: connect now, reconnect with
backoff until ``central_disconnect``. Returns False when no loop.

### `central_disconnect(self, address: str) -> bool`

### `central_read(self, address: str, char_uuid: str, timeout: float = 8.0) -> Optional[bytes]`

Blocking read on a live central link — run on the BLE loop,
waited on from the caller thread. None when unreachable.

### `central_write(self, address: str, char_uuid: str, data: bytes) -> bool`

Write ``data`` to ``char_uuid`` on a live central link.
Returns False when no such session/loop — callers retry later.

### `source_id(self) -> str`

`@property`

### `present(self) -> bool`

`@property`

### `seen_now(self) -> List[Dict[str, Any]]`

Devices currently inside the presence window.

### `capability(self) -> Dict[str, Any]`

``/api/v1/capabilities`` bluetooth block.

**Internal methods**

### `_conf(self, key: str, default: Any) -> Any`

### `_salt(self) -> bytes`

Per-node HMAC key for anonymous subject ids — lazily persisted.

### `_run(self) -> None`

### `async _observer_task(self) -> None`

Duty-cycled scan: on-window / off-window, or continuous when
``ble.duty_on_s`` is 0. Survives transient adapter errors.

### `_on_adv(self, adv: Advertisement) -> None`

Backend → normalized observation (runs on the BLE loop).

### `async _sweep_task(self) -> None`

Presence edges: devices silent for ``gone_after_s`` flip to
seen:false (enrolled only — anonymous churn stays off the wire).

### `_presence(self, dev: Dict[str, Any], seen: bool, window_s: float, now: float) -> Observation`

### `_handler(self, key: str, default: Callable) -> Callable`

### `_node_info_default(self) -> Dict[str, Any]`

### `async _peripheral_task(self) -> None`

Host the commissioning GATT service + presence advertisement so
the phone app discovers this node as 'room*' over BLE. Runs on the
BLE asyncio loop; import-guarded dbus_next decides availability.
Always-on: discovery works provisioned or not; the provisioning
manager supplies the wifi handlers once it starts.

### `_spawn_central(self, session: _CentralSession) -> None`

### `async _central_task(self, session: _CentralSession) -> None`

### `_state_cb(self, session: _CentralSession, up: bool) -> None`

### `_emit_observation(self, obs: Observation) -> None`

## Internal functions

### `_norm_mac(address: str) -> str`

### `_lan_ip() -> str`

Primary LAN IPv4 — UDP-connect trick (no traffic is sent).
