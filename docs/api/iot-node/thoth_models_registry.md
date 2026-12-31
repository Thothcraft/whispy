# `thoth.models.registry`

<small>`thoth/models/registry.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/models/registry.py)</small>

Runtime model registry — persistent runtime_model_id across restarts.

Each installed model gets a stable ``runtime_model_id`` persisted to
``~/.thoth/models.json`` so deployment acknowledgements and predictions
survive daemon restarts (Architecture v3.0 §19).

## class `RuntimeModel`

A model installed on this node.

### `__init__(self, runtime_model_id: str, name: str, processor: str, config: Dict[str, Any], active: bool = False, artifact_path: Optional[str] = None, deployment_id: Optional[str] = None)`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Dict[str, Any]) -> 'RuntimeModel'`

`@classmethod`

### `processor_impl(self)`

Lazy-load the whispy processor for this model.

## class `ModelRegistry`

Persistent registry of installed runtime models.

### `__init__(self, path: Optional[Path] = None)`

### `install(self, name: str, processor: str, config: Dict[str, Any], *, artifact_path: Optional[str] = None, deployment_id: Optional[str] = None, runtime_model_id: Optional[str] = None) -> RuntimeModel`

Install a model; returns the RuntimeModel with a stable ID.

### `get(self, runtime_model_id: str) -> Optional[RuntimeModel]`

### `activate(self, runtime_model_id: str, active: bool = True) -> bool`

### `remove(self, runtime_model_id: str) -> bool`

### `list(self) -> List[RuntimeModel]`

### `active(self) -> List[RuntimeModel]`

**Internal methods**

### `_load(self) -> Dict[str, RuntimeModel]`

### `_save(self) -> None`
