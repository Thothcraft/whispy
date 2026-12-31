# `utils.memory.memory_api_contract`

<small>`utils/memory/memory_api_contract.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/memory_api_contract.py)</small>

Authoritative memory API field contract.

Canonical lifecycle fields (`memory_tier` plus serialized `layer`) are only
product-visible for users whose request is routed through canonical memory.
Legacy users must stay untiered at API boundaries so desktop/mobile clients do
not infer Short-term/Long-term rollout state from internal defaults.

**`CANONICAL_LIFECYCLE_FIELDS`** = `frozenset({'memory_tier', 'layer', 'tier', 'expires_at'})`

**`BELIEF_VIEW_FIELDS`** = `frozenset({'currency', 'currency_band', 'as_of', 'half_life_days', 'belief_class', 'belief_computed_at'})`

**`MEMORY_INTERNAL_FIELDS`** = `frozenset({'memory_only', 'memory_default_memory', 'memory_source', 'memory_policy', 'source', 'policy', 'cursor', 'read`


## class `MemoryApiExposure(str, Enum)`

- **`LEGACY`** = `'legacy'`
- **`CANONICAL`** = `'canonical'`

## Functions

### `memory_provenance_timestamps(value: Dict[str, Any]) -> Dict[str, Any]`

Expose only timestamp provenance; never infer extraction from capture.

### `memory_api_payload(value: BaseModel | Dict[str, Any], exposure: MemoryApiExposure) -> Dict[str, Any]`

Serialize one memory for the requested API exposure.

### `memory_api_payloads(values: Iterable[BaseModel | Dict[str, Any]], exposure: MemoryApiExposure) -> list[Dict[str, Any]]`

### `memory_write_payload(value: BaseModel | Dict[str, Any], exposure: MemoryApiExposure) -> Dict[str, Any]`

Serialize one memory for persistence through the selected memory system.

## Internal functions

### `_payload(value: BaseModel | Dict[str, Any]) -> Dict[str, Any]`
