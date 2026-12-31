# `thoth.bluetooth.pinebuds`

<small>`thoth/bluetooth/pinebuds.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/bluetooth/pinebuds.py)</small>

PineBuds Pro (thothBuds firmware) link — central-role status/gesture
subscription and voice-session feedback.

The buds expose the Thoth wearable service ``thoth.wear/v1``
(``a06302xx-01c4-4d1e-9b2f-0011778899aa``, see
``architecture/wearables-integration.md`` §3). Every characteristic is
auth-gated on the firmware side, so the node must be *bonded* with the
buds — ``central_connect`` goes through BlueZ, which pairs on the first
``insufficient authentication`` ATT error when the adapter is set
pairable (``bluetoothctl pairable on``; agent ``NoInputNoOutput``).

Emits:

* ``wearable.status.v1`` — battery / link flags / session state, on
  change (≤1 Hz by firmware contract).
* ``wearable.gesture.v1`` — one observation per gesture mapped to a
  Thoth action; also forwarded as a ``wearable_gesture`` node event so
  Brain automations can react without polling evidence.

**`_BASE`** = `'-01c4-4d1e-9b2f-0011778899aa'`

**`SERVICE`** = `'a0630200' + _BASE`

**`CHAR_INFO`** = `'a0630201' + _BASE`

**`CHAR_STATUS`** = `'a0630202' + _BASE`

**`CHAR_EVENT`** = `'a0630203' + _BASE`

**`CHAR_CONTROL`** = `'a0630204' + _BASE`

**`CHAR_DEV_NAME`** = `'0000ffc4-0000-1000-8000-00805f9b34fb'`

**`BUDS_NAME`** = `'thothBuds'`

**`PROTO`** = `1`

**`CAP_GESTURE_EVENTS`** = `1 << 0`

**`CAP_BATTERY`** = `1 << 1`

**`CAP_SESSION_FEEDBACK`** = `1 << 2`

**`CAP_ANC`** = `1 << 3`

**`CAP_TWS_PEER_STATUS`** = `1 << 4`

**`CAP_MIC_HFP`** = `1 << 5`

**`FLAG_TWS_LINKED`** = `1 << 0`

**`FLAG_A2DP_STREAMING`** = `1 << 1`

**`FLAG_SCO_CALL`** = `1 << 2`

**`FLAG_ANC_ON`** = `1 << 3`

**`FLAG_CHARGING`** = `1 << 4`

**`FLAG_ROLE_MASTER`** = `1 << 5`

**`SESSION_STATES`** = `{0: 'idle', 1: 'listening', 2: 'processing', 3: 'speaking'}`

**`SIDES`** = `{0: None, 1: 'left', 2: 'right'}`

**`GESTURES`** = `{1: 'single_tap', 2: 'double_tap', 3: 'triple_tap', 4: 'long_press'}`

**`ACTIONS`** = `{0: 'none', 1: 'play_pause', 2: 'next_track', 3: 'previous_track', 4: 'volume_up', 5: 'volume_down', 6: 'toggle_anc', 7:`

**`THOTH_ACTION_MIN`** = `16`

**`OP_SESSION_STATE`** = `1`

**`OP_EVENT_MASK`** = `2`

**`OP_EPOCH`** = `3`


## class `BudsInfo`

Decorators: `dataclass`

- **`proto`** = `int`
- **`firmware`** = `str`
- **`side`** = `Optional[str]`
- **`caps`** = `int`

### `capabilities(self) -> Dict[str, bool]`

## class `PinebudsLink`

One enrolled pair of buds: status/gesture subscribe + session
feedback writes, driven by a managed central session.

### `__init__(self, ble: Any, address: str, subject: str, emit: Callable[[Observation], Any], source_id: str, emit_event: Optional[Callable[[str, Dict[str, Any]], Any]] = None)`

### `attach(self) -> bool`

### `detach(self) -> None`

### `connected(self) -> bool`

`@property`

### `set_session_state(self, state: str) -> bool`

Voice-session feedback: idle/listening/processing/speaking.

### `set_event_mask(self, all_gestures: bool) -> bool`

### `status(self) -> Dict[str, Any]`

**Internal methods**

### `_on_state(self, address: str, up: bool) -> None`

### `_on_status(self, data: bytes) -> None`

### `_on_event(self, data: bytes) -> None`

## Functions

### `parse_info(data: bytes) -> Optional[BudsInfo]`

INFO: ``<BBBBBHB`` proto, fw major/minor/patch, side, caps, rsv.

### `parse_status(data: bytes) -> Optional[Dict[str, Any]]`

STATUS: ``<BIBBBB`` seq, tick_ms, batt_local, batt_peer, flags,
session → JSON-safe dict.

### `parse_event(data: bytes) -> Optional[Dict[str, Any]]`

EVENT: ``<BIBBH`` seq, tick_ms, side, gesture, action.

### `encode_session_state(state: str) -> bytes`

### `encode_event_mask(all_gestures: bool) -> bytes`

### `encode_epoch(epoch_ms: Optional[int] = None) -> bytes`
