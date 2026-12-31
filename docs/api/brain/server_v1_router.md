# `server.v1.router`

<small>`server/v1/router.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/router.py)</small>

Brain v1 API router - the versioned public contract.

Mounted at ``/v1`` alongside the legacy ``/api`` namespace. Every remote
client (Whispy, Thoth, thothHUB, mobile) converges on these endpoints.

**`_PROCESSOR_TYPES`** = `{'rule', 'torchscript', 'fusion'}`

**`_LANGUAGE_CODES`** = `{entry['code'] for entry in _AVAILABLE_LANGUAGES}`


## Functions

### `async get_account(current_user: User = Depends(get_current_user)) -> AccountV1`

`@router.get('/account', response_model=AccountV1)`

### `async list_devices(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> DeviceListV1`

`@router.get('/devices', response_model=DeviceListV1)`

All approved devices - online AND offline (mobile/hub parity).

### `async get_device(device_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> DeviceV1`

`@router.get('/devices/{device_id}', response_model=DeviceV1)`

### `async get_device_sensors(device_id: str, current_user: User = Depends(get_scoped_principal('device:read')), db: Session = Depends(get_db)) -> SensorListV1`

`@router.get('/devices/{device_id}/sensors', response_model=SensorListV1)`

### `async get_device_actuators(device_id: str, current_user: User = Depends(get_scoped_principal('device:read')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/devices/{device_id}/actuators')`

Actuator inventory — live from the node tunnel when online,
else the last inventory the node reported in ``hardware_info``.

### `async execute_device_actuator(device_id: str, actuator_id: str, command: Dict[str, Any] = Body(...), current_user: User = Depends(get_scoped_principal('device:control')), db: Session = Depends(get_db)) -> Any`

`@router.post('/devices/{device_id}/actuators/{actuator_id}/actions')`

Relay an ActuatorCommand to the node; returns its ActionResult.

### `async get_device_predictions(device_id: str, limit: int = Query(50, ge=1, le=500), current_user: User = Depends(get_scoped_principal('predictions:read')), db: Session = Depends(get_db)) -> PredictionListV1`

`@router.get('/devices/{device_id}/predictions', response_model=PredictionListV1)`

Recent predictions extracted from the device's live chunks.

### `async list_device_captures(device_id: str, current_user: User = Depends(get_scoped_principal('capture')), db: Session = Depends(get_db)) -> CaptureListV1`

`@router.get('/devices/{device_id}/captures', response_model=CaptureListV1)`

### `async start_device_capture(device_id: str, request: CaptureStartRequestV1, current_user: User = Depends(get_scoped_principal('capture')), db: Session = Depends(get_db)) -> CaptureV1`

`@router.post('/devices/{device_id}/captures', response_model=CaptureV1, status_code=201)`

Create a durable capture and queue capture-start on its device.

The capture enters the ``requested`` state — it is *not* reported active
until the node acknowledges it. The same ``capture_id`` is used by the
client, the node command, and storage so it reconciles end to end.

### `async list_captures(device_id: Optional[str] = Query(None), current_user: User = Depends(get_scoped_principal('capture')), db: Session = Depends(get_db)) -> CaptureListV1`

`@router.get('/captures', response_model=CaptureListV1)`

### `async stop_capture(capture_id: str, current_user: User = Depends(get_scoped_principal('capture')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/captures/{capture_id}/stop')`

Queue a capture-stop for the device that owns this exact capture.

The capture→device binding is looked up from the durable record, so a
stop always targets the right device and unknown IDs return 404. The
state becomes ``stopping`` — it is not reported stopped until the node
confirms.

### `async stream_device_sensor(device_id: str, sensor_id: str, cursor: Optional[str] = Query(None), current_user: User = Depends(get_scoped_principal('sensor:stream')), db: Session = Depends(get_db)) -> StreamPageV1`

`@router.get('/devices/{device_id}/streams/{sensor_id}', response_model=StreamPageV1)`

Cursor-paged real samples for one sensor.

Brain authenticates the caller and verifies device ownership before
any sample is returned. The cursor is the last-seen chunk timestamp;
clients poll with it for incremental delivery.

### `async list_models(current_user: User = Depends(get_scoped_principal('model:deploy')), db: Session = Depends(get_db)) -> ModelListV1`

`@router.get('/models', response_model=ModelListV1)`

### `async register_model(manifest: Dict[str, Any] = Body(...), current_user: User = Depends(get_scoped_principal('model:deploy')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/models', response_model=Dict[str, Any], status_code=201)`

Register a model with a validated ``whispy-model/v1`` manifest.

Legacy ``thoth-model/v1`` manifests are accepted during the rename
transition.

### `async list_deployments_v1(device_id: Optional[str] = Query(None), current_user: User = Depends(get_scoped_principal('model:deploy')), db: Session = Depends(get_db)) -> DeploymentListV1`

`@router.get('/deployments', response_model=DeploymentListV1)`

### `async create_deployment(request: DeploymentCreateV1, current_user: User = Depends(get_scoped_principal('model:deploy')), db: Session = Depends(get_db)) -> DeploymentV1`

`@router.post('/deployments', response_model=DeploymentV1, status_code=201)`

Queue a model deployment - enters the v1 state machine at ``queued``.

### `async create_automation_key(request: Dict[str, Any] = Body(...), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/automation/keys', status_code=201)`

Mint a scoped automation key. The raw key is returned ONCE.

### `async list_automation_keys(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/automation/keys')`

### `async revoke_automation_key(key_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/automation/keys/{key_id}')`

### `async get_available_languages(current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/users/available-languages')`

### `async get_user_language(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/users/language')`

### `async set_user_language(payload: Dict[str, Any] = Body(...), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.patch('/users/language')`

## Internal functions

### `_owned_device(device_id: str, user: User, db: Session) -> Device`

Resolve a device the caller owns - tenant isolation everywhere.

### `_hw_actuators(device: Device) -> List[Dict[str, Any]]`

### `_capture_to_schema(capture: DeviceCapture, db: Session) -> CaptureV1`
