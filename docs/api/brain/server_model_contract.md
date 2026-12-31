# `server.model_contract`

<small>`server/model_contract.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/model_contract.py)</small>

Validation for portable user-provided whispy-model/v1 TorchScript classifiers.

``thoth-model/v1`` is the pre-rename name for the same metadata schema;
it is accepted on ingest and normalized to ``whispy-model/v1``.

**`MODEL_SCHEMA`** = `'whispy-model/v1'`

**`LEGACY_MODEL_SCHEMA`** = `'thoth-model/v1'`

**`SUPPORTED_MODEL_SCHEMAS`** = `frozenset({MODEL_SCHEMA, LEGACY_MODEL_SCHEMA})`


## class `ModelContractError(ValueError)`

## Functions

### `normalize_metadata(value: object) -> dict[str, Any]`

### `validate_torchscript(path: Path, metadata: object) -> dict[str, Any]`

## Internal functions

### `_positive(value: object, field: str) -> int`

### `_names(value: object) -> list[str]`
