# `thoth.deployment.manager`

<small>`thoth/deployment/manager.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/deployment/manager.py)</small>

Deployment lifecycle on the node — receive → validate → install → ack.

Mirrors the Brain v1 deployment state machine (§19) and persists state
so a daemon restart resumes cleanly.

**`_STATES`** = `('queued', 'received', 'validated', 'installed', 'acknowledged', 'active', 'failed')`


## class `DeploymentManager`

Tracks deployment state transitions on the device.

### `__init__(self, registry: ModelRegistry, path: Optional[Path] = None)`

### `state(self, deployment_id: str) -> Optional[Dict[str, Any]]`

### `receive(self, deployment_id: str, payload: Dict[str, Any]) -> Dict[str, Any]`

### `validate(self, deployment_id: str) -> Dict[str, Any]`

### `install(self, deployment_id: str) -> Dict[str, Any]`

### `acknowledge(self, deployment_id: str) -> Dict[str, Any]`

### `activate(self, deployment_id: str) -> Dict[str, Any]`

### `fail(self, deployment_id: str, stage: str, code: str, message: str) -> Dict[str, Any]`

### `process(self, deployment_id: str, payload: Dict[str, Any]) -> Dict[str, Any]`

Run the full receive→ack chain for a pushed deployment.

``deployment_id`` is the idempotency key: if this deployment already
reached ``installed``/``acknowledged``/``active`` with a runtime
model, a redelivery (e.g. a lost ack) resumes by re-acknowledging
the existing install instead of creating a duplicate runtime model.

**Internal methods**

### `_load(self) -> Dict[str, Dict[str, Any]]`

### `_save(self) -> None`

### `_artifact_bytes(payload: Dict[str, Any]) -> Optional[bytes]`

`@staticmethod`

Decode the deployment's model artifact to raw bytes.

``model_data`` may arrive as raw bytes or a base64 string; anything
else is treated as absent.

### `_set(self, deployment_id: str, state: str, **extra: Any) -> Dict[str, Any]`
