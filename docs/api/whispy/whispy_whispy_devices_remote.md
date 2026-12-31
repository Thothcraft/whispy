# `whispy.whispy.devices.remote`

<small>`whispy/whispy/devices/remote.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/devices/remote.py)</small>

Remote device — a Thoth node reached through Brain (§21, §48).

    import whispy
    client = whispy.Client()
    pi = client.device("thoth-pi-a")
    radar = pi.sensor("radar")
    for sample in radar.stream(max_samples=10):
        ...

The Pi needs no inbound public port — Brain brokers the authorized
stream over the device's outbound channel.

## class `_Http` *(internal)*

### `__init__(self, base_url: str, token: Optional[str] = None, timeout: int = 30)`

### `request(self, method: str, path: str, params: Optional[dict] = None, body: Optional[dict] = None, raw: bool = False) -> Any`

## class `_RemoteSensorHandle(SensorHandle)` *(internal)*

### `__init__(self, http: _Http, device_id: str, sensor: Sensor)`

### `info(self) -> Sensor`

`@property`

### `stream(self, max_samples: Optional[int] = None, poll_s: float = 0.25) -> Iterator[SensorSample]`

Authorized sample stream via Brain's stream endpoint.

Brain authenticates the caller, verifies ``sensor:stream`` scope
and device ownership, then relays samples from the device channel.

## class `_RemoteActuatorHandle` *(internal)*

Executes commands on an actuator through Brain's device channel.

### `__init__(self, http: _Http, device_id: str, descriptor: ActuatorDescriptor)`

### `info(self) -> ActuatorDescriptor`

`@property`

### `descriptor(self) -> ActuatorDescriptor`

`@property`

### `execute(self, command) -> ActionResult`

### `supports(self, operation: str) -> bool`

### `close(self) -> None`

## class `RemoteDevice(DeviceHandle)`

A Thoth node accessed through the Brain v1 API.

### `__init__(self, http: _Http, device: Device)`

### `info(self) -> Device`

`@property`

### `refresh(self) -> Device`

### `lan(self, timeout: int = 15)`

Reach the node's authenticated local API on the same LAN.

Uses the ``local_api`` endpoint the node advertises in its
heartbeat — Brain is only a registry; traffic stays on the LAN.
Raises :class:`NotFoundError` when the node exposes none (offline,
legacy stacks, or nodes behind another network).

### `sensors(self) -> List[Sensor]`

### `sensor(self, sensor_id_or_type: str) -> SensorHandle`

### `actuators(self) -> List[ActuatorDescriptor]`

### `actuator(self, actuator_id_or_kind: str) -> _RemoteActuatorHandle`

### `captures(self) -> List[Dict[str, Any]]`

### `start_capture(self, sensors: Optional[List[str]] = None) -> Dict[str, Any]`

### `stop_capture(self, capture_id: str) -> Dict[str, Any]`

### `predictions(self, limit: int = 50) -> List[Dict[str, Any]]`
