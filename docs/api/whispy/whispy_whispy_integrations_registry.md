# `whispy.whispy.integrations.registry`

<small>`whispy/whispy/integrations/registry.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/integrations/registry.py)</small>

Integration registry — declared external context sources/sinks.

Integrations are declared, not hardcoded: each entry describes a
provider, its direction (source/sink), and its config schema. Concrete
drivers plug in later; the registry keeps the surface stable.

## class `IntegrationRegistry`

Declared integrations: external sources and action providers.

### `__init__(self)`

### `register(self, name: str, kind: str, config_schema: Dict[str, Any] | None = None, metadata: Dict[str, Any] | None = None) -> Dict[str, Any]`

### `enable(self, name: str, config: Dict[str, Any]) -> Dict[str, Any]`

### `disable(self, name: str) -> Dict[str, Any]`

### `list(self) -> List[Dict[str, Any]]`
