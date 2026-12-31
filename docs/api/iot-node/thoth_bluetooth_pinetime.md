# `thoth.bluetooth.pinetime`

<small>`thoth/bluetooth/pinetime.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/bluetooth/pinetime.py)</small>

InfiniTime/PineTime link — central-role motion + neighbor-scan
subscription and context push.

On connect the node subscribes to the motion service and buffers
x/y/z into decimated ``imu.window.v1`` observations (the contract's
uplink unit — never the raw stream). The thoth-fork stamped char
``00030003`` (x/y/z + tick_ms + seq) is preferred: it carries the
watch's own clock and lets us count dropped notifications. Stock
firmware lacks it — ``subsystem`` tolerates the missing char and the
legacy ``00030002`` stream covers it.

When the fork's neighbor-scan service (0004) is present the watch's own
BLE sightings are relayed upstream as ``ble.rssi.v1`` — the wrist is a
third scanner viewpoint for the fleet map.

**`MOTION_SERVICE`** = `'00030000-78fc-48fe-8e23-433b3a1942d0'`

**`CHAR_RAW_MOTION`** = `'00030002-78fc-48fe-8e23-433b3a1942d0'`

**`CHAR_MOTION_STAMPED`** = `'00030003-78fc-48fe-8e23-433b3a1942d0'`

**`CHAR_SCAN_RESULT`** = `'00040001-78fc-48fe-8e23-433b3a1942d0'`

**`CHAR_SCAN_CONTROL`** = `'00040002-78fc-48fe-8e23-433b3a1942d0'`

**`_SCALE`** = `1024.0`

**`WINDOW_S`** = `2.0`

**`MAX_SAMPLES`** = `32`


## class `ImuWindowBuffer`

Accumulates motion samples; flushes a window every WINDOW_S.

### `__init__(self, window_s: float = WINDOW_S)`

### `add(self, x: float, y: float, z: float, ts: float, tick_ms: Optional[int] = None) -> None`

### `ready(self, now: float) -> bool`

### `flush(self) -> Optional[Dict[str, Any]]`

## class `PinetimeLink`

One enrolled watch: motion subscribe + context push, driven by a
managed central session on the BLE subsystem's asyncio loop.

### `__init__(self, ble: Any, address: str, subject: str, emit: Callable[[Observation], Any], source_id: str)`

### `attach(self) -> bool`

### `detach(self) -> None`

### `connected(self) -> bool`

`@property`

### `push_context(self, payload: Dict[str, Any]) -> bool`

Write the current context snapshot to the watch. Returns
False while no context char exists (fork pending) — the caller
may retry on next change.

**Internal methods**

### `_on_state(self, address: str, up: bool) -> None`

### `_on_motion_stamped(self, data: bytes) -> None`

Stamped notify (fork) — preferred stream.

### `_on_motion(self, data: bytes) -> None`

Legacy notify — stock firmware fallback; ignored once the
stamped stream proves itself (same sensor, would double-count).

### `_add_sample(self, x: float, y: float, z: float, tick_ms: Optional[int] = None) -> None`

Notification ingest — runs on the BLE loop thread.

### `_on_scan(self, data: bytes) -> None`

Watch-heard advertisers → ``ble.rssi.v1`` so Brain's map
gains the wrist viewpoint (subject ble:<MAC> — the map's join
key for the same radio seen by node+phone+watch).

## Functions

### `parse_motion(data: bytes) -> Optional[Tuple[float, float, float]]`

InfiniTime RawMotion payload: little-endian int16 x,y,z
(binary milli-g — 1 g = 1024).

### `parse_motion_stamped(data: bytes) -> Optional[Tuple[float, float, float, int, int]]`

thoth-fork stamped payload: ``<hhhIB`` — x,y,z int16 (binary
milli-g) + tick_ms uint32 (1 kHz FreeRTOS tick) + seq uint8.

### `parse_scan_results(data: bytes) -> List[Tuple[str, int, Optional[str]]]`

Neighbor-scan notify: ``[0]=seq [1]=n | mac[6] rssi(i8)
nameLen(u8) name[8]`` — returns (MAC, rssi_dbm, name) rows.
