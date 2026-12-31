# `whispy-sensor-csi.whispy_sensor_csi`

<small>`whispy-sensor-csi/whispy_sensor_csi/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-csi/whispy_sensor_csi/__init__.py)</small>

Wi-Fi CSI sensor adapter — ESP32 boards streaming CSI over serial.

esp32-csi-tool firmware prints ``CSI_DATA,...,"[i,q,...]"`` CSV lines on
its USB UART/JTAG serial port (~200 Hz). This adapter speaks only that
serial protocol — the ESP32 plugged into the node is the receiver.

- Explicit source: ``WHISPY_CSI_SOURCES`` entries ``serial:<port>[@<baud>]``
  or JSON ``{"serial_port": "...", "baud": ...}``.
- **Auto-detect**: every ``/dev/serial/by-id/usb-*`` port is probed for
  ``CSI_DATA`` lines when no serial source is declared, so a plugged-in
  ESP32 appears with zero config and no phantom sensors.

Samples carry the decoded CSI frame (``encoding csi_raw``): the raw int8
I/Q pairs base64'd in ``data`` (dashboard amp/variance views work) plus
parsed ``iq`` (list), ``rssi``, ``mac``, ``seq``, ``n_subcarriers``.

Firmware with the thoth scan extension additionally emits ``WIFI_DATA``
(promiscuous 802.11 frames: mac/kind/rssi/channel/ssid), ``BLE_DATA``
(advertiser addr/rssi/name/mfg) and ``SELF_DATA`` (device identity) lines;
these surface as ``wifi_scan``/``ble_scan``/``self`` payload types.

**`ENV_SOURCES`** = `'WHISPY_CSI_SOURCES'`

**`_SERIAL_GLOB`** = `'/dev/serial/by-id/usb-*'`

**`_DEFAULT_BAUD`** = `921600`


## class `_TcpListener` *(internal)*

Accepts board-initiated pushes (`sink=<ip>,<port>` on the board).
One shared listener per port; pending sockets are drained into
``_TcpCsiHandle``s at discovery time.

- **`_by_port`** = `Dict[int, '_TcpListener']`
- **`_lock`** = `threading.Lock()`

### `__init__(self, port: int)`

### `get(cls, port: int) -> '_TcpListener'`

`@classmethod`

### `take(self) -> List[tuple]`

### `close(self) -> None`

**Internal methods**

### `_accept_loop(self) -> None`

## class `_TcpCsiHandle(SensorHandle)` *(internal)*

Streams console lines from a board-pushed TCP connection.

### `__init__(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None, conn = None, host: Optional[str] = None, port: Optional[int] = None)`

### `board_state(self) -> Dict[str, Any]`

### `info(self)`

`@property`

### `descriptor(self) -> SensorDescriptor`

`@property`

### `stream(self, max_samples: Optional[int] = None) -> Iterator[SensorSample]`

### `latest(self) -> Optional[SensorSample]`

### `close(self) -> None`

**Internal methods**

### `_open(self) -> None`

## class `_SerialCsiHandle(SensorHandle)` *(internal)*

Streams ``CSI_DATA`` lines from an ESP32 serial port.

### `__init__(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `board_state(self) -> Dict[str, Any]`

Best-effort view of the board's reported identity + Wi-Fi
state for the provisioning chain (esp32 -> node -> app).

### `info(self)`

`@property`

### `descriptor(self) -> SensorDescriptor`

`@property`

### `stream(self, max_samples: Optional[int] = None) -> Iterator[SensorSample]`

### `latest(self) -> Optional[SensorSample]`

### `close(self) -> None`

**Internal methods**

### `_open(self) -> None`

## class `CsiSensorAdapter(SensorAdapter)`

ESP32 serial CSI sources — auto-detected or via WHISPY_CSI_SOURCES.

### `__init__(self, sources: Optional[List[Dict[str, Any]]] = None)`

### `metadata(self) -> SensorMeta`

### `discover(self) -> List[SensorDescriptor]`

### `connect(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `health(self) -> HealthReport`

### `ports_state(self) -> List[Dict[str, Any]]`

Per-board identity + Wi-Fi state as last reported on the
serial line (SELF_DATA / NET_DATA). Drives the node's
/api/v1/esp32 surface for the provisioning chain.

### `close(self) -> None`

## Functions

### `received_at_hint() -> float`

Timestamp for handle-cached state (self/net lines).

## Internal functions

### `_configured_sources() -> List[Dict[str, Any]]`

### `_serial_candidates() -> List[str]`

Stable USB-serial device paths (auto-detect scope).

### `_serial_module()`

### `_probe_serial(port: str, baud: int = _DEFAULT_BAUD, window_s: float = 2.0) -> bool`

True when the port prints esp32-csi-tool ``CSI_DATA`` lines.

### `_unquote(field: str) -> str`

### `_parse_csi_payload(text: str) -> Optional[Dict[str, Any]]`

Parse the body of a ``CSI_DATA`` line: stable positional fields
(seq, mac, rssi) + trailing quoted ``[i,q,...]`` array.

### `_parse_line(line: bytes) -> Optional[Dict[str, Any]]`

Parse one serial line from the CSI firmware.

Returns ``{"type": <payload_type>, "data": {...}}`` or ``None``.
Firmware (esp32-csi-tool + thoth scan extension) emits:

- ``CSI_DATA,seq,mac,rssi,...,"[i,q,...]"``
- ``WIFI_DATA,ms,mac,kind,rssi,ch,"ssid"``   promiscuous 802.11 frames
- ``BLE_DATA,ms,addr,addr_type,rssi,txp,"name","mfg_hex"``
- ``SELF_DATA,role,mac,"name","owner","ssid","ip"``
  (ssid/ip were added with the wifi provisioning chain; older
  firmware emits only the first five fields — both parse.)

### `_emit_sample(desc: SensorDescriptor, config: Dict[str, Any], seq, ptype: str, data: Dict[str, Any], received_at: float) -> Optional[SensorSample]`

One parsed console line → SensorSample (shared serial/TCP).
