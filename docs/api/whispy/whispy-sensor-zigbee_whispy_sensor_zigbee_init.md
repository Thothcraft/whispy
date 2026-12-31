# `whispy-sensor-zigbee.whispy_sensor_zigbee`

<small>`whispy-sensor-zigbee/whispy_sensor_zigbee/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-zigbee/whispy_sensor_zigbee/__init__.py)</small>

Zigbee (802.15.4) environment sensor — device discovery + sightings.

Two backends, both config-driven (no phantom hardware):

- ``ha`` — Home Assistant REST. Polls ``/api/states`` for entities whose
  attributes carry Zigbee identity (``ieee``, ``lqi``, ``zha``…), plus
  zigbee2mqtt-style ``bridge/state``. Gives real device inventory and
  link quality without a dedicated coordinator on the node.
- ``serial`` — a coordinator that prints ``ZB_DATA`` CSV lines, matching
  the fleet's ``*_DATA`` serial convention::

      ZB_DATA,ms,addr16,ieee,cluster,rssi,lqi,"name"
      ZB_JOIN,ms,addr16,ieee,"name"
      ZB_LEAVE,ms,addr16,ieee

  Kept forward-compatible so a future ESP32-C6 802.15.4 scan role can
  feed the same stream (the C6 shares one RF frontend with Wi-Fi/BLE,
  so it must be a dedicated dongle, not the csi_recv role).

Configure via ``WHISPY_ZIGBEE`` (JSON object or array)::

    {"type": "ha", "ha_url": "http://localhost:8123", "ha_token": "..."}
    {"type": "serial", "serial_port": "/dev/ttyUSB1", "baud": 115200}

Payload types: ``zigbee_device`` (periodic inventory + LQI),
``zigbee_state`` (entity state changes), ``zigbee_join``/``zigbee_leave``.

**`ENV_SOURCES`** = `'WHISPY_ZIGBEE'`

**`_DEFAULT_BAUD`** = `115200`

**`_ZIGBEE_ATTRS`** = `('ieee', 'device_ieee', 'lqi', 'zigbee', 'zha')`


## class `_ZigbeeHandle(SensorHandle)` *(internal)*

### `__init__(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `info(self)`

`@property`

### `descriptor(self) -> SensorDescriptor`

`@property`

### `stream(self, max_samples: Optional[int] = None) -> Iterator[SensorSample]`

### `latest(self) -> Optional[SensorSample]`

### `close(self) -> None`

**Internal methods**

### `_sample(self, ptype: str, data: Dict[str, Any]) -> SensorSample`

### `_open_serial(self) -> None`

### `_stream_serial(self) -> Iterator[SensorSample]`

### `_stream_ha(self) -> Iterator[SensorSample]`

## class `ZigbeeSensorAdapter(SensorAdapter)`

Zigbee environment via HA entities or a serial coordinator.

### `__init__(self, sources: Optional[List[Dict[str, Any]]] = None)`

### `metadata(self) -> SensorMeta`

### `discover(self) -> List[SensorDescriptor]`

### `connect(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None) -> SensorHandle`

### `health(self) -> HealthReport`

## Internal functions

### `_configured_sources() -> List[Dict[str, Any]]`

### `_unquote(field: str) -> str`

### `_parse_line(line: bytes) -> Optional[Dict[str, Any]]`

Parse one coordinator serial line. Returns {type, data} or None.

### `_ha_states(url: str, token: str, timeout: float = 10.0) -> Optional[List[Dict[str, Any]]]`

### `_ha_zigbee_entities(states: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

Entities carrying Zigbee identity attributes.
