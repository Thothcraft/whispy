# `whispy.whispy.contracts`

<small>`whispy/whispy/contracts.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/contracts.py)</small>

ThothCraft v1 shared contracts.

Single source of truth for the data structures exchanged between Whispy,
Thoth, Brain, thothHUB, and the Flutter mobile app (Architecture v3.0,
Part III — Core Contracts).

Every structure here is plain data: ``to_dict()``/``from_dict()`` round-trip
through JSON-safe types so the same contract can be validated on the edge,
in Brain, and in client SDKs.

**`PROCESSOR_TYPES`** = `('rule', 'torchscript', 'fusion')`

**`MODEL_MANIFEST_FORMAT`** = `'whispy-model/v1'`

**`MODEL_MANIFEST_FORMAT_V2`** = `'whispy-model/v2'`

**`LEGACY_MODEL_MANIFEST_FORMAT`** = `'thoth-model/v1'`

**`SUPPORTED_MANIFEST_FORMATS`** = `frozenset({MODEL_MANIFEST_FORMAT, MODEL_MANIFEST_FORMAT_V2, LEGACY_MODEL_MANIFEST_FORMAT})`

**`MINUTE_MANIFEST_FORMAT`** = `'thoth-minute/v1'`

**`SOURCE_CLASSES`** = `frozenset({'sensor', 'context'})`

**`MODEL_LIFECYCLES`** = `frozenset({'streaming', 'windowed', 'batch'})`

**`EXECUTION_CLASSES`** = `frozenset({'local', 'trusted_edge', 'managed_cloud', 'external_provider'})`


## class `ActionStatus(str, Enum)`

Actuator execution result states (§7.6 / §17).

- **`QUEUED`** = `'queued'`
- **`EXECUTING`** = `'executing'`
- **`SUCCEEDED`** = `'succeeded'`
- **`FAILED`** = `'failed'`
- **`UNSUPPORTED`** = `'unsupported'`
- **`EXPIRED`** = `'expired'`

### `terminal(self) -> bool`

`@property`

## class `DeploymentState(str, Enum)`

Deployment state machine (§19).

queued → received → validated → installed → acknowledged → active
Any stage may instead transition to ``failed``.

- **`QUEUED`** = `'queued'`
- **`RECEIVED`** = `'received'`
- **`VALIDATED`** = `'validated'`
- **`INSTALLED`** = `'installed'`
- **`ACKNOWLEDGED`** = `'acknowledged'`
- **`ACTIVE`** = `'active'`
- **`FAILED`** = `'failed'`

### `terminal(self) -> bool`

`@property`

## class `Sensor`

Sensor contract (§13).

Decorators: `dataclass`

- **`id`** = `str`
- **`type`** = `str`
- **`driver`** = `str`
- **`driver_version`** = `str`
- **`sample_rate`** = `Optional[float]`
- **`units`** = `Dict[str, str]`
- **`online`** = `bool`
- **`capabilities`** = `List[str]`
- **`metadata`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'Sensor'`

`@classmethod`

## class `SensorDescriptor`

A physical sensor instance discovered by a :class:`SensorAdapter`.

``id`` is stable across reboots whenever the adapter can supply a
persistent ``hardware_id`` (USB PnP id, serial, MAC …): it is derived
as ``<modality>-<sha1(hardware_id)[:4]>``. Without hardware identity
the id falls back to ``<modality>-<index>`` and ``stable`` is False.

Decorators: `dataclass`

- **`id`** = `str`
- **`modality`** = `str`
- **`adapter`** = `str`
- **`name`** = `str`
- **`hardware_id`** = `str`
- **`capabilities`** = `List[str]`
- **`config_schema`** = `Dict[str, Any]`
- **`stable`** = `bool`
- **`source_class`** = `str`
- **`health`** = `Dict[str, Any]`
- **`metadata`** = `Dict[str, Any]`

### `type(self) -> str`

`@property`

Canonical ``type`` view of ``modality`` (schema field name).

### `make_id(modality: str, hardware_id: str = '', index: int = 0) -> str`

`@staticmethod`

### `to_sensor(self, online: bool = True) -> 'Sensor'`

Project this descriptor to the §13 Sensor inventory contract.

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'SensorDescriptor'`

`@classmethod`

## class `ActuatorDescriptor`

A physical actuator instance discovered by an ActuatorAdapter.

Decorators: `dataclass`

- **`id`** = `str`
- **`kind`** = `str`
- **`adapter`** = `str`
- **`name`** = `str`
- **`hardware_id`** = `str`
- **`operations`** = `List[str]`
- **`capabilities`** = `List[str]`
- **`config_schema`** = `Dict[str, Any]`
- **`stable`** = `bool`
- **`metadata`** = `Dict[str, Any]`

### `make_id(kind: str, hardware_id: str = '', index: int = 0) -> str`

`@staticmethod`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'ActuatorDescriptor'`

`@classmethod`

## class `ActuatorCommand`

A single operation request sent to an actuator handle.

Wire-safe: serializes to ``{"operation": ..., "params": {...}}`` for
the LAN ``POST /api/actuators/{id}/actions`` endpoint.

Decorators: `dataclass`

- **`operation`** = `str`
- **`params`** = `Dict[str, Any]`
- **`timeout_seconds`** = `float`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'ActuatorCommand'`

`@classmethod`

## class `ModelBinding`

Binds one named model input to a concrete sensor source.

``source`` selects where the SensorHandle comes from:
``local`` (this device), ``lan`` (another Thoth node), ``brain``
(via Brain relay), or ``fixture``/``replay`` (recorded data).

Decorators: `dataclass`

- **`input_name`** = `str`
- **`sensor_id`** = `str`
- **`source`** = `str`
- **`source_device`** = `str`
- **`config`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'ModelBinding'`

`@classmethod`

## class `Device`

Device contract (§12). LAN IPs are diagnostics, never identity.

Decorators: `dataclass`

- **`id`** = `str`
- **`stable_uuid`** = `str`
- **`name`** = `str`
- **`owner`** = `Optional[str]`
- **`platform`** = `str`
- **`architecture`** = `str`
- **`software_version`** = `str`
- **`whispy_version`** = `str`
- **`online`** = `bool`
- **`last_seen`** = `Optional[float]`
- **`capabilities`** = `List[str]`
- **`sensors`** = `List[Sensor]`
- **`health`** = `Dict[str, Any]`
- **`local_api`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'Device'`

`@classmethod`

## class `SensorSample`

One timestamped measurement (§14).

``payload`` carries the real measurement — never an availability
boolean. Health/availability lives in ``metadata``/``Sensor.online``.

Decorators: `dataclass`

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

### `now(cls, device_id: str, sensor_id: str, sensor_type: str, payload: Any, *, sequence: int = 0, payload_type: str = 'auto', sample_rate: Optional[float] = None, units: Optional[Dict[str, str]] = None, **metadata: Any) -> 'SensorSample'`

`@classmethod`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'SensorSample'`

`@classmethod`

## class `ModalityState`

Explicit availability marker for one modality inside a window (§15).

Decorators: `dataclass`

- **`sensor_id`** = `str`
- **`state`** = `str`
- **`last_sample_timestamp`** = `Optional[float]`
- **`detail`** = `str`

### `to_dict(self) -> Dict[str, Any]`

## class `SensorWindow`

Synchronized multi-sensor window (§15).

``samples`` maps sensor_id → list[SensorSample]. ``modalities`` records
explicit missing/stale state so fusion processors never silently treat
absent data as valid zeros.

Decorators: `dataclass`

- **`start_timestamp`** = `float`
- **`end_timestamp`** = `float`
- **`samples`** = `Dict[str, List[SensorSample]]`
- **`modalities`** = `Dict[str, ModalityState]`
- **`preprocessing`** = `Dict[str, Any]`
- **`timing`** = `Dict[str, Any]`

### `sensors(self) -> tuple`

`@property`

### `duration(self) -> float`

`@property`

### `missing(self) -> List[str]`

### `stale(self) -> List[str]`

### `is_complete(self) -> bool`

### `to_dict(self) -> Dict[str, Any]`

## class `Prediction`

Prediction contract (§16).

Decorators: `dataclass`

- **`label`** = `str`
- **`confidence`** = `float`
- **`id`** = `str`
- **`device_id`** = `str`
- **`runtime_model_id`** = `str`
- **`task`** = `str`
- **`timestamp`** = `float`
- **`scores`** = `Dict[str, float]`
- **`source_window`** = `Optional[Dict[str, Any]]`
- **`people_count`** = `Optional[int]`
- **`metadata`** = `Dict[str, Any]`

### `attributes(self) -> Dict[str, Any]`

`@property`

Alias for ``metadata`` — model-specific result attributes.

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'Prediction'`

`@classmethod`

## class `RetryPolicy`

Decorators: `dataclass`

- **`max_attempts`** = `int`
- **`backoff_seconds`** = `float`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Optional[Mapping[str, Any]]) -> 'RetryPolicy'`

`@classmethod`

## class `ActionResult`

Explicit actuator execution outcome (§7.6).

An actuator may never report ``SUCCEEDED`` merely because its config
parsed — only after the downstream effect was confirmed or the
provider acknowledged the call.

Decorators: `dataclass`

- **`status`** = `ActionStatus`
- **`action_type`** = `str`
- **`detail`** = `str`
- **`attempts`** = `int`
- **`started_at`** = `Optional[float]`
- **`finished_at`** = `Optional[float]`
- **`response`** = `Optional[Dict[str, Any]]`

### `ok(self) -> bool`

`@property`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'ActionResult'`

`@classmethod`

## class `Action`

Action contract (§17) — binds a prediction outcome to an actuator.

Decorators: `dataclass`

- **`type`** = `str`
- **`config`** = `Dict[str, Any]`
- **`min_confidence`** = `float`
- **`trigger_labels`** = `List[str]`
- **`delay_seconds`** = `float`
- **`debounce_seconds`** = `float`
- **`cooldown_seconds`** = `float`
- **`timeout_seconds`** = `float`
- **`retry_policy`** = `RetryPolicy`
- **`result`** = `Optional[ActionResult]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'Action'`

`@classmethod`

## class `ModelInput`

One named model input.

Legacy form (still parsed)::

    {"sensor": "radar", "window_seconds": 2.0,
     "required_sample_rate": 10.0}

Capability form::

    {"name": "audio", "modality": "microphone",
     "capabilities": ["pcm_audio"],
     "constraints": {"sample_rate": 16000},
     "window_seconds": 4.0}

Compatibility becomes "does this sensor satisfy what the model
needs" rather than "is this sensor called microphone".

Decorators: `dataclass`

- **`sensor`** = `str`
- **`window_seconds`** = `float`
- **`required_sample_rate`** = `Optional[float]`
- **`name`** = `str`
- **`modality`** = `str`
- **`capabilities`** = `List[str]`
- **`constraints`** = `Dict[str, Any]`
- **`required`** = `bool`

### `__post_init__(self) -> None`

### `matches(self, sensor: 'Sensor') -> bool`

Whether a Sensor contract satisfies this input's needs.

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'ModelInput'`

`@classmethod`

## class `ModelManifest`

``whispy-model/v1`` + ``whispy-model/v2`` artifact manifest (§7/§18).

v2 adds a stable ``id``/``version``/``task`` identity, a declared
``lifecycle`` (streaming|windowed|batch), vendor-neutral ``execution``
classes, ``resources`` hints, ``privacy`` classification, and a
``config_schema``. Legacy ``thoth-model/v1`` and ``whispy-model/v1``
manifests are accepted and normalized on ``from_dict``.

Decorators: `dataclass`

- **`name`** = `str`
- **`processor`** = `str`
- **`inputs`** = `List[ModelInput]`
- **`outputs`** = `List[str]`
- **`format`** = `str`
- **`whispy_version`** = `str`
- **`artifact_sha256`** = `str`
- **`metadata`** = `Dict[str, Any]`
- **`id`** = `str`
- **`version`** = `str`
- **`task`** = `str`
- **`lifecycle`** = `str`
- **`execution`** = `List[str]`
- **`resources`** = `Dict[str, Any]`
- **`privacy`** = `Dict[str, Any]`
- **`config_schema`** = `Dict[str, Any]`

### `model_id(self) -> str`

`@property`

### `__post_init__(self) -> None`

### `validate(self) -> List[str]`

Return a list of validation errors (empty when valid).

### `verify_artifact(self, blob: bytes) -> bool`

Hash-check a model artifact against the manifest.

### `to_dict(self) -> Dict[str, Any]`

### `to_json(self) -> str`

### `from_dict(cls, data: Mapping[str, Any]) -> 'ModelManifest'`

`@classmethod`

### `from_json(cls, text: str) -> 'ModelManifest'`

`@classmethod`

## class `DeploymentFailure`

Decorators: `dataclass`

- **`stage`** = `str`
- **`code`** = `str`
- **`message`** = `str`

### `to_dict(self) -> Dict[str, Any]`

## class `Deployment`

Deployment record with explicit state machine (§19).

``runtime_model_id`` is generated at install time and persisted by the
node so it survives daemon restarts.

Decorators: `dataclass`

- **`deployment_id`** = `str`
- **`device_id`** = `str`
- **`model_id`** = `str`
- **`state`** = `DeploymentState`
- **`runtime_model_id`** = `str`
- **`failure`** = `Optional[DeploymentFailure]`
- **`created_at`** = `float`
- **`updated_at`** = `float`
- **`history`** = `List[Dict[str, Any]]`

### `transition(self, target: DeploymentState, *, failure: Optional[DeploymentFailure] = None, runtime_model_id: Optional[str] = None) -> DeploymentState`

Advance the state machine; raises on illegal transitions.

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'Deployment'`

`@classmethod`

## class `Capture`

Capture lifecycle object (§22) — a logical session, not loose files.

Decorators: `dataclass`

- **`id`** = `str`
- **`device_id`** = `str`
- **`started_at`** = `float`
- **`stopped_at`** = `Optional[float]`
- **`state`** = `str`
- **`sensors`** = `List[str]`
- **`sample_counts`** = `Dict[str, int]`
- **`metadata`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'Capture'`

`@classmethod`

## class `Observation`

One timestamped observation from any source class.

Generalizes :class:`SensorSample`: a battery reading, calendar entry,
or foreground-application record is an Observation whose source has
``source_class="context"`` — it never pretends to be a physical sensor.
Optional fields stay optional.

Decorators: `dataclass`

- **`source_id`** = `str`
- **`device_id`** = `str`
- **`timestamp`** = `float`
- **`payload`** = `Any`
- **`observation_id`** = `str`
- **`schema`** = `str`
- **`sequence`** = `int`
- **`payload_type`** = `str`
- **`sample_rate`** = `Optional[float]`
- **`units`** = `Dict[str, str]`
- **`quality`** = `Dict[str, Any]`
- **`provenance`** = `Dict[str, Any]`
- **`metadata`** = `Dict[str, Any]`
- **`confidence`** = `Optional[float]`
- **`accuracy`** = `Optional[float]`
- **`spatial_reference`** = `Optional[Dict[str, Any]]`
- **`privacy_classification`** = `Optional[str]`

### `from_sample(cls, sample: 'SensorSample', schema: str = '') -> 'Observation'`

`@classmethod`

Project a legacy SensorSample into an Observation.

### `to_sample(self, sensor_type: str = '') -> 'SensorSample'`

Project to the legacy SensorSample contract.

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'Observation'`

`@classmethod`

## class `ObservationWindow(SensorWindow)`

Synchronized multi-source window (§4/§15).

Structurally identical to :class:`SensorWindow`; ``observations`` is a
semantic alias for ``samples`` (source_id → list[Observation]).

### `observations(self) -> Dict[str, List[Any]]`

`@property`

### `sources(self) -> tuple`

`@property`

## class `ComputeCapability`

Device compute advertisement (§13).

Unknown metrics stay ``None`` — never fabricate thermal/GPU data.
Model routing matches on these capabilities, never on device names.

Decorators: `dataclass`

- **`architecture`** = `str`
- **`logical_cpu_count`** = `Optional[int]`
- **`memory_total_mb`** = `Optional[int]`
- **`memory_available_mb`** = `Optional[int]`
- **`gpu`** = `List[Dict[str, Any]]`
- **`accelerators`** = `List[str]`
- **`vram_mb`** = `Optional[int]`
- **`storage_available_mb`** = `Optional[int]`
- **`battery`** = `Optional[Dict[str, Any]]`
- **`charging`** = `Optional[bool]`
- **`thermal`** = `Optional[Dict[str, Any]]`
- **`network`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'ComputeCapability'`

`@classmethod`

## class `InferencePolicy`

Normalized execution policy (§14).

One canonical representation: ``allowed``/``preferred`` subsets of
EXECUTION_CLASSES plus constraints. Convenience strings
(``local_only``, ``prefer_local``, ``prefer_edge``, ``cloud_only``,
``automatic``) map into this via :meth:`from_string`.

Decorators: `dataclass`

- **`allowed`** = `List[str]`
- **`preferred`** = `List[str]`
- **`max_latency_ms`** = `Optional[float]`
- **`max_cost`** = `Optional[float]`
- **`queue_if_unavailable`** = `bool`
- **`privacy`** = `Dict[str, Any]`
- **`_PRESETS`** = `{'local_only': (['local'], ['local']), 'prefer_local': (['local', 'trusted_edge'], ['local', 'trusted_edge']), 'prefer_e`

### `from_string(cls, preset: str) -> 'InferencePolicy'`

`@classmethod`

### `__post_init__(self) -> None`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Optional[Mapping[str, Any]]) -> 'InferencePolicy'`

`@classmethod`

## class `InferenceTarget`

A resolved execution destination (§14).

Decorators: `dataclass`

- **`execution_class`** = `str`
- **`device_id`** = `str`
- **`worker_id`** = `str`
- **`provider`** = `str`
- **`endpoint`** = `str`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'InferenceTarget'`

`@classmethod`

## class `InferenceRequest`

Source-bound inference request (§14/§16).

``bindings`` maps model input names to source ids; ``source_device``
selects where each source lives. No provider-specific fields — those
belong to the provider implementation, never the request.

Decorators: `dataclass`

- **`model_id`** = `str`
- **`bindings`** = `Dict[str, str]`
- **`policy`** = `InferencePolicy`
- **`request_id`** = `str`
- **`source_device`** = `str`
- **`target`** = `Optional[InferenceTarget]`
- **`window_seconds`** = `Optional[float]`
- **`config`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'InferenceRequest'`

`@classmethod`

## class `InferenceTrace`

Complete provenance for one inference run (§15).

Decorators: `dataclass`

- **`model_id`** = `str`
- **`model_version`** = `str`
- **`artifact_hash`** = `str`
- **`runtime_id`** = `str`
- **`execution_device`** = `str`
- **`execution_class`** = `str`
- **`input_bindings`** = `Dict[str, str]`
- **`input_interval`** = `Optional[Dict[str, float]]`
- **`inference_timestamp`** = `float`
- **`latency_ms`** = `Optional[float]`
- **`confidence`** = `Optional[float]`
- **`cpu_percent`** = `Optional[float]`
- **`gpu_percent`** = `Optional[float]`
- **`estimated_cost`** = `Optional[float]`
- **`actual_cost`** = `Optional[float]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'InferenceTrace'`

`@classmethod`

## class `InferenceResult`

Canonical inference output (§15).

Decorators: `dataclass`

- **`request_id`** = `str`
- **`prediction`** = `Optional[Prediction]`
- **`trace`** = `Optional[InferenceTrace]`
- **`status`** = `str`
- **`error`** = `str`
- **`outputs`** = `Dict[str, Any]`

### `ok(self) -> bool`

`@property`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'InferenceResult'`

`@classmethod`

## class `Relationship`

Subject–predicate–object edge in the context graph (§32).

Decorators: `dataclass`

- **`subject`** = `str`
- **`predicate`** = `str`
- **`object`** = `str`
- **`valid_from`** = `float`
- **`valid_until`** = `Optional[float]`
- **`confidence`** = `float`
- **`source`** = `str`
- **`provenance`** = `Dict[str, Any]`
- **`id`** = `str`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'Relationship'`

`@classmethod`

## class `ContextEvidence`

One piece of evidence feeding a ContextState (§34).

Wraps an observation or prediction with provenance. Predictions are
evidence — never truth.

Decorators: `dataclass`

- **`key`** = `str`
- **`value`** = `Any`
- **`timestamp`** = `float`
- **`id`** = `str`
- **`source_id`** = `str`
- **`device_id`** = `str`
- **`prediction_id`** = `str`
- **`observation_id`** = `str`
- **`model_id`** = `str`
- **`model_version`** = `str`
- **`confidence`** = `Optional[float]`
- **`execution_class`** = `str`
- **`provenance`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'ContextEvidence'`

`@classmethod`

## class `ContextState`

A derived context statement with evidence links (§34).

Decorators: `dataclass`

- **`key`** = `str`
- **`value`** = `Any`
- **`confidence`** = `float`
- **`since`** = `float`
- **`id`** = `str`
- **`entity_id`** = `str`
- **`evidence_ids`** = `List[str]`
- **`estimator`** = `str`
- **`valid_until`** = `Optional[float]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'ContextState'`

`@classmethod`

## class `ContextEvent`

A discrete transition emitted when a ContextState changes (§34).

Decorators: `dataclass`

- **`key`** = `str`
- **`event_type`** = `str`
- **`timestamp`** = `float`
- **`id`** = `str`
- **`entity_id`** = `str`
- **`state_id`** = `str`
- **`value`** = `Any`
- **`previous_value`** = `Any`
- **`confidence`** = `Optional[float]`
- **`provenance`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'ContextEvent'`

`@classmethod`

## class `MinuteSourceData`

Per-source series inside a minute — timestamps are authoritative.

Decorators: `dataclass`

- **`source_id`** = `str`
- **`modality`** = `str`
- **`timestamps`** = `List[float]`
- **`values`** = `List[Any]`
- **`second_offsets`** = `List[float]`
- **`units`** = `Dict[str, str]`
- **`quality`** = `Dict[str, Any]`
- **`metadata`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'MinuteSourceData'`

`@classmethod`

## class `MinuteManifest`

``thoth-minute/v1`` — canonical minute container manifest (§9).

Replaces the legacy chunk-oriented capture manifest as the domain
temporal abstraction. ``start_timestamp`` is authoritative; a minute
may contain multiple heterogeneous sources, predictions, events and
annotations. Never assume 60 samples.

Decorators: `dataclass`

- **`minute_id`** = `str`
- **`device_id`** = `str`
- **`start_timestamp`** = `float`
- **`format`** = `str`
- **`end_timestamp`** = `Optional[float]`
- **`duration_seconds`** = `Optional[float]`
- **`sources`** = `List[MinuteSourceData]`
- **`predictions`** = `List[Dict[str, Any]]`
- **`events`** = `List[Dict[str, Any]]`
- **`annotations`** = `List[Dict[str, Any]]`
- **`labels`** = `Dict[str, Any]`
- **`quality`** = `Dict[str, Any]`
- **`source_metadata`** = `Dict[str, Any]`
- **`files`** = `Dict[str, str]`
- **`checksums`** = `Dict[str, str]`
- **`metadata`** = `Dict[str, Any]`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'MinuteManifest'`

`@classmethod`

## Internal functions

### `_short_hash(text: str, length: int = 4) -> str`
