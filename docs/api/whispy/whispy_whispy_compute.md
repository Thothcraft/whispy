# `whispy.whispy.compute`

<small>`whispy/whispy/compute.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/compute.py)</small>

Device compute capability probe (§13).

Reports what the platform actually exposes. Unknown metrics stay
``None`` — never fabricate thermal or GPU data. Model routing matches
on these capabilities, never on device names.

## Functions

### `probe_compute(storage_path: Optional[str] = None) -> ComputeCapability`

Probe this machine's compute capability.

### `model_fits(manifest_resources: Dict[str, Any], capability: ComputeCapability) -> List[str]`

Return unmet resource requirements (empty = compatible).

``manifest_resources`` comes from a whispy-model/v2 ``resources``
block, e.g. ``{"min_memory_mb": 1024, "requires_gpu": true,
"accelerators": ["tpu"]}``.

## Internal functions

### `_thermal() -> Optional[Dict[str, Any]]`

Temperatures only when the OS exposes them; else None.

### `_battery() -> tuple`

### `_gpus() -> List[Dict[str, Any]]`

Best-effort GPU inventory; empty list when undetectable.
