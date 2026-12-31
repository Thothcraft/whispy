# `server.v1.schemas`

<small>`server/v1/schemas.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/schemas.py)</small>

Pydantic schemas for the Brain v1 contract (Architecture v3.0 Part III).

These mirror ``whispy.contracts`` - the same shapes validated on the
edge, in Brain, and in every client.

## class `SensorV1(BaseModel)`

- **`id`** = `str`
- **`type`** = `str`
- **`driver`** = `str`
- **`driver_version`** = `str`
- **`sample_rate`** = `Optional[float]`
- **`units`** = `Dict[str, str]`
- **`online`** = `bool`
- **`capabilities`** = `List[str]`
- **`metadata`** = `Dict[str, Any]`

## class `DeviceV1(BaseModel)`

- **`id`** = `str`
- **`stable_uuid`** = `str`
- **`name`** = `str`
- **`owner`** = `Optional[str]`
- **`platform`** = `str`
- **`architecture`** = `str`
- **`software_version`** = `str`
- **`whispy_version`** = `str`
- **`online`** = `bool`
- **`last_seen`** = `Optional[str]`
- **`capabilities`** = `List[str]`
- **`sensors`** = `List[SensorV1]`
- **`health`** = `Dict[str, Any]`
- **`local_api`** = `Dict[str, Any]`

## class `DeviceListV1(BaseModel)`

- **`devices`** = `List[DeviceV1]`
- **`count`** = `int`

## class `SensorListV1(BaseModel)`

- **`device_id`** = `str`
- **`sensors`** = `List[SensorV1]`

## class `SensorSampleV1(BaseModel)`

- **`device_id`** = `str`
- **`sensor_id`** = `str`
- **`sensor_type`** = `str`
- **`timestamp`** = `float`
- **`sequence`** = `int`
- **`payload_type`** = `str`
- **`payload`** = `Any`
- **`sample_rate`** = `Optional[float]`
- **`units`** = `Dict[str, str]`
- **`metadata`** = `Dict[str, Any]`

## class `StreamPageV1(BaseModel)`

Cursor-paged sample stream response (remote streaming section 9.4).

- **`device_id`** = `str`
- **`sensor_id`** = `str`
- **`samples`** = `List[SensorSampleV1]`
- **`cursor`** = `Optional[str]`
- **`state`** = `str`

## class `PredictionV1(BaseModel)`

- **`id`** = `str`
- **`device_id`** = `str`
- **`runtime_model_id`** = `str`
- **`timestamp`** = `float`
- **`label`** = `str`
- **`confidence`** = `float`
- **`scores`** = `Dict[str, float]`
- **`source_window`** = `Optional[Dict[str, Any]]`
- **`metadata`** = `Dict[str, Any]`

## class `PredictionListV1(BaseModel)`

- **`device_id`** = `str`
- **`predictions`** = `List[PredictionV1]`

## class `CaptureV1(BaseModel)`

- **`id`** = `str`
- **`device_id`** = `str`
- **`started_at`** = `Optional[float]`
- **`stopped_at`** = `Optional[float]`
- **`state`** = `str`
- **`sensors`** = `List[str]`
- **`sample_counts`** = `Dict[str, int]`
- **`metadata`** = `Dict[str, Any]`

## class `CaptureListV1(BaseModel)`

- **`captures`** = `List[CaptureV1]`

## class `CaptureStartRequestV1(BaseModel)`

- **`sensors`** = `List[str]`

## class `ModelInputV1(BaseModel)`

- **`sensor`** = `str`
- **`window_seconds`** = `float`
- **`required_sample_rate`** = `Optional[float]`

## class `ModelManifestV1(BaseModel)`

``whispy-model/v1`` artifact manifest (section 18).

Legacy ``thoth-model/v1`` is still accepted by the registration
endpoint during the rename transition.

- **`format`** = `str`
- **`name`** = `str`
- **`processor`** = `str`
- **`inputs`** = `List[ModelInputV1]`
- **`outputs`** = `List[str]`
- **`whispy_version`** = `str`
- **`artifact_sha256`** = `str`
- **`metadata`** = `Dict[str, Any]`

## class `ModelV1(BaseModel)`

- **`id`** = `str`
- **`name`** = `str`
- **`processor`** = `str`
- **`sensor`** = `Optional[str]`
- **`task`** = `Optional[str]`
- **`visibility`** = `str`
- **`manifest`** = `Optional[ModelManifestV1]`
- **`created_at`** = `Optional[str]`

## class `ModelListV1(BaseModel)`

- **`models`** = `List[ModelV1]`

## class `DeploymentV1(BaseModel)`

- **`deployment_id`** = `str`
- **`device_id`** = `str`
- **`model_id`** = `str`
- **`state`** = `str`
- **`runtime_model_id`** = `str`
- **`failure`** = `Optional[Dict[str, Any]]`
- **`created_at`** = `Optional[str]`
- **`updated_at`** = `Optional[str]`

## class `DeploymentListV1(BaseModel)`

- **`deployments`** = `List[DeploymentV1]`

## class `DeploymentCreateV1(BaseModel)`

- **`model_id`** = `str`
- **`device_id`** = `str`

## class `AccountV1(BaseModel)`

- **`user_id`** = `int`
- **`username`** = `str`
- **`email`** = `Optional[str]`
- **`plan`** = `str`
- **`entitlements`** = `Dict[str, Any]`
