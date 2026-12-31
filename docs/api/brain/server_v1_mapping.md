# `server.v1.mapping`

<small>`server/v1/mapping.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/mapping.py)</small>

Map Brain ORM objects to v1 contract dicts.

Single place where the legacy schema is translated into the versioned
public contract - clients never see legacy field names.

**`_DEPLOYMENT_STATE_MAP`** = `{'pending': 'queued', 'queued': 'queued', 'delivered': 'acknowledged', 'received': 'received', 'validated': 'validated',`


## Functions

### `sensors_from_hardware(device: Any) -> List[Dict[str, Any]]`

Extract the sensor inventory reported by the node.

### `device_to_v1(device: Any, *, include_sensors: bool = True) -> Dict[str, Any]`

Device ORM -> DeviceV1 contract dict.

### `model_to_v1(model: Any) -> Dict[str, Any]`

TrainedModel ORM -> ModelV1 contract dict.

### `deployment_to_v1(dep: Any) -> Dict[str, Any]`

DeviceDeployment ORM -> DeploymentV1 contract dict.

The v1 state machine rides in the payload JSON so older rows still
map cleanly: ``payload.v1_state`` wins, else legacy ``status`` maps.

### `capture_to_v1(capture: Any, device_uuid: str) -> Dict[str, Any]`

DeviceCapture ORM -> CaptureV1 contract dict.

### `chunk_to_samples(chunk: Any, device_uuid: str, sensor_id: Optional[str] = None) -> List[Dict[str, Any]]`

Flatten a live capture chunk into SensorSampleV1-shaped dicts.

Chunks carry ``features``/``model_predictions`` payloads; each
sensor-bearing entry becomes a real sample - never an availability
boolean.

## Internal functions

### `_hw_info(device: Any) -> Dict[str, Any]`
